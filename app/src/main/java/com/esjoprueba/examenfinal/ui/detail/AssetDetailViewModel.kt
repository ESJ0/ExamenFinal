package com.esjoprueba.examenfinal.ui.detail

import android.app.Application
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import com.esjoprueba.examenfinal.data.model.Asset
import com.esjoprueba.examenfinal.data.repository.CryptoRepository
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.launch

sealed class AssetDetailUiState {
    object Loading : AssetDetailUiState()
    data class Success(
        val asset: Asset,
        val isOnline: Boolean,
        val lastUpdate: String?
    ) : AssetDetailUiState()
    data class Error(val message: String) : AssetDetailUiState()
}

class AssetDetailViewModel(application: Application) : AndroidViewModel(application) {
    private val repository = CryptoRepository(application)

    private val _uiState = MutableStateFlow<AssetDetailUiState>(AssetDetailUiState.Loading)
    val uiState: StateFlow<AssetDetailUiState> = _uiState.asStateFlow()

    fun loadAsset(assetId: String) {
        viewModelScope.launch {
            _uiState.value = AssetDetailUiState.Loading

            val result = repository.getAssetById(assetId)

            if (result.isSuccess) {
                val (asset, isOnline) = result.getOrNull()!!
                val lastUpdate = if (!isOnline) {
                    repository.getLastUpdateTime()
                } else {
                    null
                }

                _uiState.value = AssetDetailUiState.Success(
                    asset = asset,
                    isOnline = isOnline,
                    lastUpdate = lastUpdate
                )
            } else {
                _uiState.value = AssetDetailUiState.Error(
                    message = "No se pudo cargar la información del activo."
                )
            }
        }
    }

    override fun onCleared() {
        super.onCleared()
        repository.close()
    }
}