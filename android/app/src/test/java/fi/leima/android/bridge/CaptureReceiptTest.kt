package fi.leima.android.bridge

import org.json.JSONObject
import org.junit.Assert.*
import org.junit.Test
import java.security.KeyPairGenerator
import java.security.Signature
import java.security.spec.ECGenParameterSpec
import java.util.Base64

class CaptureReceiptTest {
    @Test fun signatureBindsExactPayloadAndAllFiles() {
        val pair = KeyPairGenerator.getInstance("EC").apply { initialize(ECGenParameterSpec("secp256r1")) }.generateKeyPair()
        val files = mapOf("metadata.json" to "{\"url\":\"https://example.org/\",\"appVersion\":\"0.1.0\"}".toByteArray(),
            "visible-text.txt" to "Lähdeaineisto".toByteArray())
        val challenge = JSONObject().put("id", "challenge-id").put("nonce", "nonce")
        val receipt = JSONObject(CaptureReceipt.signWithKey(files, challenge, pair.private, pair.public).toString(Charsets.UTF_8))
        val decoder = Base64.getDecoder()
        val raw = decoder.decode(receipt.getString("payloadBase64"))
        val verifier = Signature.getInstance("SHA256withECDSA")
        verifier.initVerify(pair.public)
        verifier.update("leima-capture-receipt-v1\u0000".toByteArray()); verifier.update(raw)
        assertTrue(verifier.verify(decoder.decode(receipt.getString("signatureBase64Der"))))
        val payload = JSONObject(raw.toString(Charsets.UTF_8))
        assertEquals("nonce", payload.getJSONObject("challenge").getString("nonce"))
        assertEquals(BrowserCaptureStore.sha256Hex(files.getValue("visible-text.txt")), payload.getJSONObject("files").getString("visible-text.txt"))
        verifier.initVerify(pair.public); verifier.update(raw)
        assertFalse(verifier.verify(decoder.decode(receipt.getString("signatureBase64Der"))))
    }
}
