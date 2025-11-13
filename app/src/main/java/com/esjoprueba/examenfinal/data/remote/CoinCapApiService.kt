package com.esjoprueba.examenfinal.data.remote

import com.esjoprueba.examenfinal.data.model.Asset
import com.esjoprueba.examenfinal.data.model.AssetResponse
import com.esjoprueba.examenfinal.data.model.AssetsResponse
import io.ktor.client.*
import io.ktor.client.call.*
import io.ktor.client.plugins.*
import io.ktor.client.plugins.contentnegotiation.*
import io.ktor.client.plugins.logging.*
import io.ktor.client.request.*
import io.ktor.serialization.kotlinx.json.*
import kotlinx.serialization.json.Json

class CoinCapApiService {
    private val client = HttpClient {
        install(ContentNegotiation) {
            json(Json {
                ignoreUnknownKeys = true
                isLenient = true
            })
        }

        install(Logging) {
            logger = Logger.DEFAULT
            level = LogLevel.INFO
        }

        defaultRequest {
            url("https://rest.coincap.io/v3/")
            header("Authorization", "Bearer 6f8c2f757cc81e9950a05aeed8292abff853114ebc731977f3f5a580b1e9371a")
        }
    }

    suspend fun getAssets(): Result<List<Asset>> {
        return try {
            val response: AssetsResponse = client.get("assets").body()
            Result.success(response.data)
        } catch (e: Exception) {
            Result.failure(e)
        }
    }

    suspend fun getAssetById(id: String): Result<Asset> {
        return try {
            val response: AssetResponse = client.get("assets/$id").body()
            Result.success(response.data)
        } catch (e: Exception) {
            Result.failure(e)
        }
    }

    fun close() {
        client.close()
    }
}