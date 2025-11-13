package com.esjoprueba.examenfinal

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.runtime.Composable
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.compose.rememberNavController
import androidx.navigation.toRoute
import com.esjoprueba.examenfinal.navigation.AssetDetail
import com.esjoprueba.examenfinal.navigation.AssetsList
import com.esjoprueba.examenfinal.ui.assets.AssetsListScreen
import com.esjoprueba.examenfinal.ui.detail.AssetDetailScreen
import com.esjoprueba.examenfinal.ui.theme.CryptoTrackerTheme

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            CryptoTrackerTheme {
                AppNavHost()
            }
        }
    }
}

@Composable
fun AppNavHost() {
    val navController = rememberNavController()

    NavHost(navController = navController, startDestination = AssetsList) {
        composable<AssetsList> {
            AssetsListScreen(
                onAssetClick = { assetId ->
                    navController.navigate(AssetDetail(assetId))
                }
            )
        }

        composable<AssetDetail> { backStackEntry ->
            val assetDetail: AssetDetail = backStackEntry.toRoute()
            AssetDetailScreen(
                assetId = assetDetail.assetId,
                onNavigateBack = {
                    navController.popBackStack()
                }
            )
        }
    }
}