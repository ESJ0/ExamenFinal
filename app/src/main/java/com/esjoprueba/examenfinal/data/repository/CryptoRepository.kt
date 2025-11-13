package com.esjoprueba.examenfinal.data.repository

import android.content.Context
import com.esjoprueba.examenfinal.data.local.DataStoreManager
import com.esjoprueba.examenfinal.data.model.Asset
import com.esjoprueba.examenfinal.data.remote.CoinCapApiService

class CryptoRepository(context: Context) {
    private val apiService = CoinCapApiService()
    private val dataStoreManager = DataStoreManager(context)

    suspend fun getAssets(forceOnline: Boolean = false): Result<Pair<List<Asset>, Boolean>> {
        return try {
            val result = apiService.getAssets()

            if (result.isSuccess) {
                val assets = result.getOrNull() ?: emptyList()
                // Retornamos los datos online con indicador true (es data reciente)
                Result.success(Pair(assets, true))
            } else {
                // Si falla, intentamos obtener datos locales
                val localAssets = dataStoreManager.getAssets()
                if (localAssets != null && localAssets.isNotEmpty()) {
                    Result.success(Pair(localAssets, false))
                } else {
                    Result.failure(result.exceptionOrNull() ?: Exception("No data available"))
                }
            }
        } catch (e: Exception) {
            // En caso de excepción, intentamos datos locales
            val localAssets = dataStoreManager.getAssets()
            if (localAssets != null && localAssets.isNotEmpty()) {
                Result.success(Pair(localAssets, false))
            } else {
                Result.failure(e)
            }
        }
    }

    suspend fun getAssetById(id: String): Result<Pair<Asset, Boolean>> {
        return try {
            val result = apiService.getAssetById(id)

            if (result.isSuccess) {
                val asset = result.getOrNull()
                if (asset != null) {
                    Result.success(Pair(asset, true))
                } else {
                    // Intentar obtener de datos locales
                    val localAsset = dataStoreManager.getAssetById(id)
                    if (localAsset != null) {
                        Result.success(Pair(localAsset, false))
                    } else {
                        Result.failure(Exception("Asset not found"))
                    }
                }
            } else {
                // Si falla, intentamos obtener datos locales
                val localAsset = dataStoreManager.getAssetById(id)
                if (localAsset != null) {
                    Result.success(Pair(localAsset, false))
                } else {
                    Result.failure(result.exceptionOrNull() ?: Exception("Asset not found"))
                }
            }
        } catch (e: Exception) {
            // En caso de excepción, intentamos datos locales
            val localAsset = dataStoreManager.getAssetById(id)
            if (localAsset != null) {
                Result.success(Pair(localAsset, false))
            } else {
                Result.failure(e)
            }
        }
    }

    suspend fun saveAssetsOffline(assets: List<Asset>) {
        dataStoreManager.saveAssets(assets)
    }

    suspend fun getLastUpdateTime(): String? {
        return dataStoreManager.getLastUpdateTimeSync()
    }

    suspend fun hasOfflineData(): Boolean {
        return dataStoreManager.hasOfflineData()
    }

    fun close() {
        apiService.close()
    }
}