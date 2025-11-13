package com.esjoprueba.examenfinal.data.local

import android.content.Context
import androidx.datastore.core.DataStore
import androidx.datastore.preferences.core.Preferences
import androidx.datastore.preferences.core.edit
import androidx.datastore.preferences.core.stringPreferencesKey
import androidx.datastore.preferences.preferencesDataStore
import com.esjoprueba.examenfinal.data.model.Asset
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.flow.map
import kotlinx.serialization.encodeToString
import kotlinx.serialization.json.Json
import java.text.SimpleDateFormat
import java.util.*

private val Context.dataStore: DataStore<Preferences> by preferencesDataStore(name = "crypto_tracker")

class DataStoreManager(private val context: Context) {

    companion object {
        private val ASSETS_KEY = stringPreferencesKey("assets_data")
        private val LAST_UPDATE_KEY = stringPreferencesKey("last_update")
    }

    private val json = Json {
        ignoreUnknownKeys = true
        isLenient = true
    }

    suspend fun saveAssets(assets: List<Asset>) {
        val timestamp = SimpleDateFormat("dd/MM/yyyy HH:mm:ss", Locale.getDefault()).format(Date())

        context.dataStore.edit { prefs ->
            prefs[ASSETS_KEY] = json.encodeToString(assets)
            prefs[LAST_UPDATE_KEY] = timestamp
        }
    }

    suspend fun getAssets(): List<Asset>? {
        return try {
            val assetsJson = context.dataStore.data.first()[ASSETS_KEY]
            assetsJson?.let { json.decodeFromString<List<Asset>>(it) }
        } catch (e: Exception) {
            null
        }
    }

    fun getLastUpdateTime(): Flow<String?> {
        return context.dataStore.data.map { prefs ->
            prefs[LAST_UPDATE_KEY]
        }
    }

    suspend fun getLastUpdateTimeSync(): String? {
        return context.dataStore.data.first()[LAST_UPDATE_KEY]
    }

    suspend fun getAssetById(id: String): Asset? {
        return try {
            val assets = getAssets()
            assets?.find { it.id == id }
        } catch (e: Exception) {
            null
        }
    }

    suspend fun hasOfflineData(): Boolean {
        return getAssets()?.isNotEmpty() == true
    }
}