package com.pocketcraft.server

import org.junit.Assert.*
import org.junit.Test
import java.io.IOException
import java.net.ConnectException
import java.net.SocketTimeoutException

class ModDownloadRetryPolicyTest {
    @Test fun retriesTransientHttpStatuses() {
        assertTrue(ModDownloadRetryPolicy.isRetryable(IOException("Download failed (HTTP 429)")))
        assertTrue(ModDownloadRetryPolicy.isRetryable(IOException("Download failed (HTTP 500)")))
        assertTrue(ModDownloadRetryPolicy.isRetryable(IOException("Download failed (HTTP 503)")))
    }

    @Test fun retriesTransientSocketFailures() {
        assertTrue(ModDownloadRetryPolicy.isRetryable(SocketTimeoutException("read timed out")))
        assertTrue(ModDownloadRetryPolicy.isRetryable(ConnectException("connection reset")))
    }

    @Test fun doesNotRetryPermanentOrIntegrityFailures() {
        listOf("Download failed (HTTP 404)", "Download failed (HTTP 410)",
            "Download failed (HTTP 403)", "File checksum does not match Modrinth",
            "Only approved HTTPS download links are supported").forEach {
            assertFalse(it, ModDownloadRetryPolicy.isRetryable(IOException(it)))
        }
    }

    @Test fun usesBoundedBackoff() {
        assertEquals(500L, ModDownloadRetryPolicy.delayMillis(0))
        assertEquals(1_000L, ModDownloadRetryPolicy.delayMillis(1))
        assertEquals(2_000L, ModDownloadRetryPolicy.delayMillis(2))
        assertEquals(2_000L, ModDownloadRetryPolicy.delayMillis(10))
    }
}
