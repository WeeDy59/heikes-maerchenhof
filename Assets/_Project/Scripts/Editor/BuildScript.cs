using System;
using System.IO;
using UnityEditor;
using UnityEditor.Build;
using UnityEditor.Build.Reporting;
using UnityEngine;

namespace HeikesMaerchenhof.EditorTools
{
    /// <summary>Baut die APK – per Menü auf dem eigenen Rechner oder automatisch bei GitHub.</summary>
    public static class BuildScript
    {
        [MenuItem("Tools/Heikes Maerchenhof/4. Build Android APK", false, 20)]
        public static void BuildFromMenu()
        {
            string path = EditorUtility.SaveFilePanel("APK speichern", "", "HeikesMaerchenhof-v" + PlayerSettings.bundleVersion + ".apk", "apk");
            if (string.IsNullOrEmpty(path)) return;
            if (!File.Exists(CompleteProjectSetupEditor.FarmScene)) CompleteProjectSetupEditor.Generate();
            CompleteProjectSetupEditor.ConfigurePlayer();
            BuildReport r = Build(path);
            bool ok = r.summary.result == BuildResult.Succeeded;
            EditorUtility.DisplayDialog("Heikes Märchenhof", ok ? "Fertig! Die APK liegt hier:\n" + path : "Der Bau ist nicht gelungen. Die roten Meldungen in der Konsole verraten, warum.", "Gut");
            if (ok) EditorUtility.RevealInFinder(path);
        }

        private static string Argument(string name)
        {
            string[] a = Environment.GetCommandLineArgs();
            for (int i = 0; i < a.Length - 1; i++) if (a[i] == "-" + name) return a[i + 1].StartsWith("-") ? "" : a[i + 1];
            return "";
        }

        /// <summary>
        /// Geheimes kommt beim Bau auf dem eigenen Rechner aus Umgebungsvariablen: Startparameter schreibt Unity
        /// im Klartext in seine Protokolldatei. GitHub Actions übergibt weiterhin Startparameter.
        /// </summary>
        private static string Secret(string argument, string variable)
        {
            string v = Environment.GetEnvironmentVariable(variable);
            return string.IsNullOrEmpty(v) ? Argument(argument) : v;
        }

        /// <summary>Generator für die Kommandozeile: endet mit Fehlercode, wenn die Prüfung etwas findet.</summary>
        public static void GenerateFromCommandLine()
        {
            try
            {
                Debug.Log(CompleteProjectSetupEditor.Generate());
                if (Application.isBatchMode) EditorApplication.Exit(ProjectValidator.Problems.Count == 0 ? 0 : 1);
            }
            catch (Exception e)
            {
                Debug.LogException(e);
                if (Application.isBatchMode) EditorApplication.Exit(1);
            }
        }

        /// <summary>Pfad und Name des Schlüssels sollen nicht in den Projekteinstellungen im Repository landen.</summary>
        private static void ForgetKeystore()
        {
            PlayerSettings.Android.useCustomKeystore = false;
            PlayerSettings.Android.keystoreName = "";
            PlayerSettings.Android.keystorePass = "";
            PlayerSettings.Android.keyaliasName = "";
            PlayerSettings.Android.keyaliasPass = "";
            AssetDatabase.SaveAssets();
        }

        /// <summary>Einstieg für die Kommandozeile und GitHub Actions (buildMethod im Workflow).</summary>
        public static void BuildAndroid()
        {
            try
            {
                CompleteProjectSetupEditor.Generate();
                string version = Argument("buildVersion");
                if (version.Length > 0 && version != "none") PlayerSettings.bundleVersion = version.TrimStart('v');
                int code;
                if (int.TryParse(Argument("androidVersionCode"), out code) && code > 0) PlayerSettings.Android.bundleVersionCode = code;
                string store = Secret("androidKeystoreName", "HEIKE_KEYSTORE");
                if (store.Length > 0)
                {
                    PlayerSettings.Android.useCustomKeystore = true;
                    PlayerSettings.Android.keystoreName = Path.GetFullPath(store);
                    PlayerSettings.Android.keystorePass = Secret("androidKeystorePass", "HEIKE_KEYSTORE_PASS");
                    PlayerSettings.Android.keyaliasName = Secret("androidKeyaliasName", "HEIKE_KEYALIAS");
                    PlayerSettings.Android.keyaliasPass = Secret("androidKeyaliasPass", "HEIKE_KEYALIAS_PASS");
                }
                string path = Argument("customBuildPath");
                if (path.Length == 0) path = "build/Android/HeikesMaerchenhof.apk";
                if (!path.EndsWith(".apk")) path += ".apk";
                BuildReport r;
                try { r = Build(path); }
                finally { if (store.Length > 0) ForgetKeystore(); }
                if (r.summary.result != BuildResult.Succeeded)
                {
                    Debug.LogError("Der Bau ist nicht gelungen: " + r.summary.totalErrors + " Fehler.");
                    if (Application.isBatchMode) EditorApplication.Exit(1);
                    return;
                }
                Debug.Log("APK fertig: " + path);
                if (Application.isBatchMode) EditorApplication.Exit(0);
            }
            catch (Exception e)
            {
                Debug.LogException(e);
                if (Application.isBatchMode) EditorApplication.Exit(1);
            }
        }

        private static BuildReport Build(string path)
        {
            string dir = Path.GetDirectoryName(path);
            if (!string.IsNullOrEmpty(dir)) Directory.CreateDirectory(dir);
            EditorUserBuildSettings.buildAppBundle = false;
            return BuildPipeline.BuildPlayer(new BuildPlayerOptions
            {
                scenes = new[] { CompleteProjectSetupEditor.MenuScene, CompleteProjectSetupEditor.FarmScene },
                locationPathName = path,
                target = BuildTarget.Android,
                targetGroup = BuildTargetGroup.Android,
                options = BuildOptions.CompressWithLz4HC
            });
        }
    }
}
