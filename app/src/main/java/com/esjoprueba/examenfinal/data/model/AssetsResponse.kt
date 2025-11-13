package com.esjoprueba.examenfinal.data.model

import kotlinx.serialization.Serializable

@Serializable
data class AssetsResponse(
    val data: List<Asset>,
    val timestamp: Long
)

@Serializable
data class AssetResponse(
    val data: Asset,
    val timestamp: Long
)

@Serializable
data class Asset(
    val id: String,
    val rank: String,
    val symbol: String,
    val name: String,
    val supply: String,
    val maxSupply: String? = null,
    val marketCapUsd: String,
    val volumeUsd24Hr: String,
    val priceUsd: String,
    val changePercent24Hr: String,
    val vwap24Hr: String? = null,
    val explorer: String? = null
) {
    fun getPriceFormatted(): String {
        return try {
            val price = priceUsd.toDouble()
            "$${"%.2f".format(price)}"
        } catch (e: Exception) {
            "$$priceUsd"
        }
    }

    fun getChangeFormatted(): String {
        return try {
            val change = changePercent24Hr.toDouble()
            "${if (change > 0) "+" else ""}${"%.2f".format(change)}%"
        } catch (e: Exception) {
            "$changePercent24Hr%"
        }
    }

    fun isPositiveChange(): Boolean {
        return try {
            changePercent24Hr.toDouble() > 0
        } catch (e: Exception) {
            false
        }
    }

    fun getSupplyFormatted(): String {
        return try {
            val supplyValue = supply.toDouble()
            String.format("%,.0f", supplyValue)
        } catch (e: Exception) {
            supply
        }
    }

    fun getMaxSupplyFormatted(): String {
        return try {
            maxSupply?.let {
                val maxSupplyValue = it.toDouble()
                String.format("%,.0f", maxSupplyValue)
            } ?: "N/A"
        } catch (e: Exception) {
            maxSupply ?: "N/A"
        }
    }

    fun getMarketCapFormatted(): String {
        return try {
            val marketCap = marketCapUsd.toDouble()
            String.format("$%,.0f", marketCap)
        } catch (e: Exception) {
            "$$marketCapUsd"
        }
    }
}