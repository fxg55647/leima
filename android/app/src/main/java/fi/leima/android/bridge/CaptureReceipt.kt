package fi.leima.android.bridge

import android.security.keystore.KeyGenParameterSpec
import android.security.keystore.KeyProperties
import org.json.JSONObject
import java.security.KeyPairGenerator
import java.security.KeyStore
import java.security.PrivateKey
import java.security.PublicKey
import java.security.Signature
import java.security.spec.ECGenParameterSpec
import java.util.Base64

/** Signs exact UTF-8 payload bytes; no cross-language JSON canonicalization required. */
object CaptureReceipt {
    private const val ALIAS = "leima-browser-capture-v1"
    private val domain = "leima-capture-receipt-v1\u0000".toByteArray(Charsets.UTF_8)

    fun sign(files: Map<String, ByteArray>, challenge: JSONObject?): ByteArray {
        val store = KeyStore.getInstance("AndroidKeyStore").apply { load(null) }
        if (!store.containsAlias(ALIAS)) {
            KeyPairGenerator.getInstance(KeyProperties.KEY_ALGORITHM_EC, "AndroidKeyStore").apply {
                initialize(KeyGenParameterSpec.Builder(ALIAS, KeyProperties.PURPOSE_SIGN)
                    .setDigests(KeyProperties.DIGEST_SHA256)
                    .setAlgorithmParameterSpec(ECGenParameterSpec("secp256r1")).build())
            }.generateKeyPair()
        }
        val entry = store.getEntry(ALIAS, null) as KeyStore.PrivateKeyEntry
        return signWithKey(files, challenge, entry.privateKey, entry.certificate.publicKey)
    }

    internal fun signWithKey(files: Map<String, ByteArray>, challenge: JSONObject?, privateKey: PrivateKey, publicKey: PublicKey): ByteArray {
        val metadata = JSONObject(files.getValue("metadata.json").toString(Charsets.UTF_8))
        val digests = JSONObject()
        files.forEach { (name, data) -> digests.put(name, BrowserCaptureStore.sha256Hex(data)) }
        val payload = JSONObject().put("schemaVersion", 1).put("files", digests)
            .put("url", metadata.get("url")).put("appVersion", metadata.get("appVersion"))
            .put("challenge", challenge ?: JSONObject.NULL).toString().toByteArray(Charsets.UTF_8)
        val signature = Signature.getInstance("SHA256withECDSA").apply {
            initSign(privateKey); update(domain); update(payload)
        }.sign()
        val encoder = Base64.getEncoder()
        return JSONObject().put("algorithm", "SHA256withECDSA")
            .put("payloadBase64", encoder.encodeToString(payload))
            .put("publicKeySpkiDerBase64", encoder.encodeToString(publicKey.encoded))
            .put("signatureBase64Der", encoder.encodeToString(signature))
            .toString().toByteArray(Charsets.UTF_8)
    }
}
