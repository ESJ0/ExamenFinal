package com.esjoprueba.examenfinal.ui.assets

import android.app.Application
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import com.esjoprueba.examenfinal.data.model.Asset
import com.esjoprueba.examenfinal.data.repository.CryptoRepository
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.launch

sealed class AssetsUiState {
    object Loading : AssetsUiState()
    data class Success(
        val assets: List<Asset>,
        val isOnline: Boolean,
        val lastUpdate: String?
    ) : AssetsUiState()
    data class Error(val message: String) : AssetsUiState()
}

class AssetsViewModel(application: Application) : AndroidViewModel(application) {
    private val repository = CryptoRepository(application)

    private val _uiState = MutableStateFlow<AssetsUiState>(AssetsUiState.Loading)
    val uiState: StateFlow<AssetsUiState> = _uiState.asStateFlow()

    init {
        loadAssets()
    }

    fun loadAssets() {
        viewModelScope.launch {
            _uiState.value = AssetsUiState.Loading

            val result = repository.getAssets()

            if (result.isSuccess) {
                val (assets, isOnline) = result.getOrNull()!!
                val lastUpdate = if (!isOnline) {
                    repository.getLastUpdateTime()
                } else {
                    null
                }

                _uiState.value = AssetsUiState.Success(
                    assets = assets,
                    isOnline = isOnline,
                    lastUpdate = lastUpdate
                )
            } else {
                _uiState.value = AssetsUiState.Error(
                    message = "No se pudo cargar la información."
                )
            }
        }
    }

    fun saveOffline() {
        viewModelScope.launch {
            val currentState = _uiState.value
            if (currentState is AssetsUiState.Success) {
                repository.saveAssetsOffline(currentState.assets)

                // Recargar para actualizar el timestamp
                val lastUpdate = repository.getLastUpdateTime()
                _uiState.value = currentState.copy(lastUpdate = lastUpdate)
            }
        }
    }

    override fun onCleared() {
        super.onCleared()
        repository.close()
    }
}