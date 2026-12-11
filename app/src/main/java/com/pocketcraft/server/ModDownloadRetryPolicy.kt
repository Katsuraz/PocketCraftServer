package com.pocketcraft.server

import java.io.IOException
import java.net.ConnectException
import java.net.SocketException
import java.net.SocketTimeoutException

/** Retry only transient transport/server failures; never retry missing or untrusted artifacts. */
internal object ModDownloadRetryPolicy {
    fun isRetryable(failure: IOException): Boolean {
        if (failure is SocketTimeoutException ||
            failure is ConnectException ||
            failure is SocketException) return true
        val message = failure.message.orEmpty()
        val status = Regex("HTTP\\s+(\\d{3})", RegexOption.IGNORE_CASE)
            .find(message)?.groupValues?.getOrNull(1)?.toIntOrNull()
        return status == 429 || (status != null && status in 500..599)
    }

    fun delayMillis(attempt: Int): Long =
        when (attempt) { 0 -> 500L; 1 -> 1_000L; else -> 2_000L }
}
