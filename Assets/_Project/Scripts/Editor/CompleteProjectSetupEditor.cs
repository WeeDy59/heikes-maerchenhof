using System;
using System.Collections.Generic;
using System.IO;
using System.Text;
using TMPro;
using UnityEditor;
using UnityEditor.Build;
using UnityEditor.SceneManagement;
using UnityEditor.U2D;
using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.InputSystem.UI;
using UnityEngine.Rendering;
using UnityEngine.SceneManagement;
using UnityEngine.TextCore.LowLevel;
using UnityEngine.UI;

namespace HeikesMaerchenhof.EditorTools
{
    /// <summary>
    /// Baut das komplette Spiel zusammen: Bilder, Schriften, Materialien, Musikplätze, Prefabs, Szenen und
    /// Android-Einstellungen. Jeder Schritt darf beliebig oft wiederholt werden.
    /// </summary>
    public static class CompleteProjectSetupEditor
    {
        public const string Root = "Assets/_Project/";
        public const string MenuScene = Root + "Scenes/MainMenu.unity";
        public const string FarmScene = Root + "Scenes/FarmGameplay.unity";
        private const string LibraryPath = Root + "Resources/SpriteLibrary.asset";
        private const string AudioPath = Root + "Resources/AudioConfig.asset";
        private const string FontFolder = Root + "Art/Fonts/";
        private const string Prefabs = Root + "Prefabs/";

        private const string Charset = " !\"#%&'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[]_abcdefghijklmnopqrstuvwxyzÄÖÜßäöüéèàêç„“”‚‘’–—…€·•";

        // ------------------------------------------------------------------ Menü

        [MenuItem("Tools/Heikes Maerchenhof/1. Generate Complete Game", false, 1)]
        public static void GenerateFromMenu()
        {
            if (!EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo()) return;
            string report = Generate();
            Debug.Log(report);
            EditorUtility.DisplayDialog("Heikes Märchenhof", report, "Wunderbar!");
        }

        [MenuItem("Tools/Heikes Maerchenhof/2. Refresh Custom Art & Music Overrides", false, 2)]
        public static void RefreshFromMenu()
        {
            AssetDatabase.Refresh();
            foreach (string folder in new[] { Root + "Art/Overrides", Root + "Art/External_Free", Root + "Audio" }) Reimport(folder);
            SpriteLibrary lib = BuildLibrary();
            AudioConfig audio = BuildAudio();
            AssetDatabase.SaveAssets();
            string report = "Bilder in der Bibliothek: " + lib.keys.Count + "\nEigene Bilder: " + CustomSprites().Count + "\n" + MusicReport(audio);
            Debug.Log(report);
            EditorUtility.DisplayDialog("Eigene Bilder und Musik", report, "Schön!");
        }

        [MenuItem("Tools/Heikes Maerchenhof/3. Validate Project & Android Settings", false, 3)]
        public static void ValidateFromMenu()
        {
            string report = ProjectValidator.Run();
            Debug.Log(report);
            EditorUtility.DisplayDialog("Projektprüfung", report, "Alles klar");
        }

        // ------------------------------------------------------------------ Ablauf

        public static string Generate()
        {
            try
            {
                Step("Ordner anlegen", 0.02f);
                foreach (string f in new[] { "Art/Generated", "Art/Overrides", "Art/External_Free", "Audio/Music", "Audio/SFX_Free", "Materials", "Prefabs/UI", "Prefabs/World", "Resources", "Scenes" }) Directory.CreateDirectory(Root + f);
                AssetDatabase.Refresh();

                Step("Fehlende Bilder malen", 0.06f);
                PaintMissing();

                Step("Bilder einrichten", 0.15f);
                CheckImports();

                Step("Schriften vorbereiten", 0.35f);
                TMP_FontAsset headline = BuildFont("Maerchenhof-Headline.ttf", "Headline SDF");
                TMP_FontAsset body = BuildFont("Nunito-Black.ttf", "Body SDF");
                if (headline != null && body != null) Fallback(headline, body);

                Step("Materialien mischen", 0.45f);
                SpriteLibrary lib = BuildLibrary();
                lib.headlineFont = headline;
                lib.bodyFont = body;
                lib.windMaterial = BuildMaterial("Wind", "Heikes Maerchenhof/StorybookWind");
                lib.shimmerMaterial = BuildMaterial("Feenschimmer", "Heikes Maerchenhof/FairyShimmer");
                lib.waterMaterial = BuildMaterial("Wasser", "Heikes Maerchenhof/CozyWater");
                EditorUtility.SetDirty(lib);

                Step("Bilder bündeln", 0.55f);
                BuildAtlases();

                Step("Musik verknüpfen", 0.62f);
                AudioConfig audio = BuildAudio();
                AssetDatabase.SaveAssets();
                Art.Reset();

                Step("Android einstellen", 0.68f);
                ConfigurePlayer();

                Step("Hauptmenü bauen", 0.76f);
                BuildMenuScene();
                Step("Märchenhof bauen", 0.86f);
                BuildFarmScene();
                EditorBuildSettings.scenes = new[] { new EditorBuildSettingsScene(MenuScene, true), new EditorBuildSettingsScene(FarmScene, true) };
                AssetDatabase.SaveAssets();
                EditorSceneManager.OpenScene(MenuScene);

                Step("Alles prüfen", 0.96f);
                return "Heikes Märchenhof ist fertig zusammengebaut.\n\n" + MusicReport(audio) + "\n\n" + ProjectValidator.Run() + "\n\nDrücke jetzt oben auf Play!";
            }
            finally { EditorUtility.ClearProgressBar(); }
        }

        private static void Step(string text, float p)
        {
            if (!Application.isBatchMode) EditorUtility.DisplayProgressBar("Heikes Märchenhof", text + " …", p);
            else Debug.Log("[Märchenhof] " + text);
        }

        private static void Reimport(string folder)
        {
            if (AssetDatabase.IsValidFolder(folder)) AssetDatabase.ImportAsset(folder, ImportAssetOptions.ImportRecursive | ImportAssetOptions.ForceUpdate);
        }

        // ------------------------------------------------------------------ Bilder

        private static void PaintMissing()
        {
            bool any = false;
            foreach (SpriteSpec spec in StorybookSpriteGenerator.AllSpecs)
            {
                string file = Root + "Art/Generated/" + spec.Key + ".png";
                if (File.Exists(file)) continue;
                var tex = new Texture2D(spec.W, spec.H, TextureFormat.RGBA32, false);
                tex.SetPixels32(StorybookSpriteGenerator.Paint(spec));
                tex.Apply();
                File.WriteAllBytes(file, tex.EncodeToPNG());
                UnityEngine.Object.DestroyImmediate(tex);
                any = true;
            }
            if (any) AssetDatabase.Refresh();
        }

        /// <summary>Beim ersten Öffnen kann Unity Bilder importiert haben, bevor unsere Regeln geladen waren.</summary>
        private static void CheckImports()
        {
            var again = new List<string>();
            foreach (string guid in AssetDatabase.FindAssets("t:Texture2D", new[] { Root + "Art" }))
            {
                string path = AssetDatabase.GUIDToAssetPath(guid);
                var t = AssetImporter.GetAtPath(path) as TextureImporter;
                if (t == null) continue;
                bool icon = path.Contains("/AppIcon/");
                bool ok = icon ? t.textureType == TextureImporterType.Default : t.textureType == TextureImporterType.Sprite && t.spriteImportMode == SpriteImportMode.Single && !t.mipmapEnabled;
                ArtEntry e;
                if (ok && !icon && ArtImportSettings.Table.TryGetValue(Path.GetFileNameWithoutExtension(path), out e) && path.Contains("/World/"))
                    ok = Mathf.Abs(t.spritePixelsPerUnit - e.ppu) < 0.01f && Vector2.Distance(t.spritePivot, new Vector2(e.px, e.py)) < 0.001f;
                if (!ok) again.Add(path);
            }
            if (again.Count == 0) return;
            try
            {
                AssetDatabase.StartAssetEditing();
                foreach (string p in again)
                {
                    var t = (TextureImporter)AssetImporter.GetAtPath(p);
                    ArtImportSettings.Apply(t, p);
                    t.SaveAndReimport();
                }
            }
            finally { AssetDatabase.StopAssetEditing(); }
            AssetDatabase.Refresh();
        }

        private static Dictionary<string, Sprite> Collect(string folder)
        {
            var d = new Dictionary<string, Sprite>();
            if (!AssetDatabase.IsValidFolder(folder)) return d;
            foreach (string guid in AssetDatabase.FindAssets("t:Sprite", new[] { folder }))
            {
                string p = AssetDatabase.GUIDToAssetPath(guid);
                var s = AssetDatabase.LoadAssetAtPath<Sprite>(p);
                if (s != null) d[Path.GetFileNameWithoutExtension(p)] = s;
            }
            return d;
        }

        /// <summary>Overrides gewinnt vor External_Free, beide gewinnen vor den mitgelieferten Bildern.</summary>
        private static Dictionary<string, Sprite> CustomSprites()
        {
            Dictionary<string, Sprite> d = Collect(Root + "Art/External_Free");
            foreach (KeyValuePair<string, Sprite> p in Collect(Root + "Art/Overrides")) d[p.Key] = p.Value;
            return d;
        }

        private static SpriteLibrary BuildLibrary()
        {
            var lib = AssetDatabase.LoadAssetAtPath<SpriteLibrary>(LibraryPath);
            if (lib == null)
            {
                lib = ScriptableObject.CreateInstance<SpriteLibrary>();
                AssetDatabase.CreateAsset(lib, LibraryPath);
            }
            var all = new SortedDictionary<string, Sprite>(StringComparer.Ordinal);
            foreach (string folder in new[] { "Art/Generated", "Art/World" })
                foreach (KeyValuePair<string, Sprite> p in Collect(Root + folder)) all[p.Key] = p.Value;
            foreach (KeyValuePair<string, Sprite> p in CustomSprites()) all[p.Key] = p.Value;
            lib.keys = new List<string>(all.Keys);
            lib.sprites = new List<Sprite>(all.Values);
            EditorUtility.SetDirty(lib);
            return lib;
        }

        private static Material BuildMaterial(string name, string shaderName)
        {
            Shader shader = Shader.Find(shaderName);
            if (shader == null) shader = Shader.Find("Universal Render Pipeline/2D/Sprite-Unlit-Default");
            string path = Root + "Materials/" + name + ".mat";
            var m = AssetDatabase.LoadAssetAtPath<Material>(path);
            if (m == null)
            {
                m = new Material(shader);
                AssetDatabase.CreateAsset(m, path);
            }
            else m.shader = shader;
            m.enableInstancing = false;
            EditorUtility.SetDirty(m);
            return m;
        }

        /// <summary>Fasst kleine Bilder in gemeinsamen Texturen zusammen. Das spart dem Handy viele Zeichenaufrufe.</summary>
        private static void BuildAtlases()
        {
            try
            {
                EditorSettings.spritePackerMode = SpritePackerMode.SpriteAtlasV2;
                Atlas("Hof", new[] { "Art/World/Pflanzen", "Art/World/Deko", "Art/World/Gebaeude" }, TextureImporterFormat.ASTC_5x5);
                Atlas("Figuren", new[] { "Art/World/Figuren" }, TextureImporterFormat.ASTC_5x5);
                Atlas("Waren", new[] { "Art/World/Waren" }, TextureImporterFormat.ASTC_5x5);
                Atlas("Oberflaeche", new[] { "Art/Generated" }, TextureImporterFormat.ASTC_4x4);
            }
            catch (Exception e)
            {
                Debug.LogWarning("Die Bilder konnten nicht gebündelt werden. Das Spiel läuft trotzdem, nur mit mehr Zeichenaufrufen: " + e.Message);
            }
        }

        private static void Atlas(string name, string[] folders, TextureImporterFormat format)
        {
            string path = Root + "Art/Atlas_" + name + ".spriteatlasv2";
            if (AssetImporter.GetAtPath(path) == null)
            {
                var atlas = new SpriteAtlasAsset();
                var list = new List<UnityEngine.Object>();
                foreach (string f in folders) list.Add(AssetDatabase.LoadAssetAtPath<DefaultAsset>(Root + f));
                atlas.Add(list.ToArray());
                SpriteAtlasAsset.Save(atlas, path);
                AssetDatabase.ImportAsset(path, ImportAssetOptions.ForceSynchronousImport);
            }
            var i = AssetImporter.GetAtPath(path) as SpriteAtlasImporter;
            if (i == null) return;
            SpriteAtlasPackingSettings p = i.packingSettings;
            p.enableRotation = false;
            p.enableTightPacking = false;
            p.enableAlphaDilation = true;
            p.padding = 4;
            i.packingSettings = p;
            SpriteAtlasTextureSettings t = i.textureSettings;
            t.generateMipMaps = false;
            t.filterMode = FilterMode.Bilinear;
            t.sRGB = true;
            t.readable = false;
            i.textureSettings = t;
            TextureImporterPlatformSettings a = i.GetPlatformSettings("Android");
            a.overridden = true;
            a.maxTextureSize = 4096;
            a.format = format;
            i.SetPlatformSettings(a);
            i.includeInBuild = true;
            i.SaveAndReimport();
        }

        // ------------------------------------------------------------------ Schriften

        private static TMP_FontAsset BuildFont(string file, string assetName)
        {
            string path = FontFolder + assetName + ".asset";
            var old = AssetDatabase.LoadAssetAtPath<TMP_FontAsset>(path);
            if (old != null && old.atlasTexture != null && old.material != null) return old;
            var font = AssetDatabase.LoadAssetAtPath<Font>(FontFolder + file);
            if (font == null) return TMP_Settings.defaultFontAsset;
            if (old != null) AssetDatabase.DeleteAsset(path);
            TMP_FontAsset f = TMP_FontAsset.CreateFontAsset(font, 90, 9, GlyphRenderMode.SDFAA, 1024, 1024, AtlasPopulationMode.Dynamic, true);
            if (f == null) return TMP_Settings.defaultFontAsset;
            f.name = assetName;
            AssetDatabase.CreateAsset(f, path);
            string missing;
            f.TryAddCharacters(Charset, out missing);
            if (!string.IsNullOrEmpty(missing)) Debug.LogWarning("In der Schrift „" + file + "“ fehlen: " + missing);
            for (int i = 0; i < f.atlasTextures.Length; i++)
            {
                Texture2D t = f.atlasTextures[i];
                if (t == null || AssetDatabase.Contains(t)) continue;
                t.name = assetName + " Atlas" + (i > 0 ? " " + i : "");
                AssetDatabase.AddObjectToAsset(t, f);
            }
            if (!AssetDatabase.Contains(f.material))
            {
                f.material.name = assetName + " Material";
                AssetDatabase.AddObjectToAsset(f.material, f);
            }
            EditorUtility.SetDirty(f);
            AssetDatabase.SaveAssets();
            return f;
        }

        private static void Fallback(TMP_FontAsset headline, TMP_FontAsset body)
        {
            TMP_FontAsset standard = TMP_Settings.defaultFontAsset;
            headline.fallbackFontAssetTable = new List<TMP_FontAsset> { body };
            body.fallbackFontAssetTable = standard != null && standard != body ? new List<TMP_FontAsset> { standard } : new List<TMP_FontAsset>();
            EditorUtility.SetDirty(headline);
            EditorUtility.SetDirty(body);
        }

        // ------------------------------------------------------------------ Musik und Geräusche

        private static AudioClip FindClip(string folder, string name)
        {
            foreach (string guid in AssetDatabase.FindAssets("t:AudioClip", new[] { folder }))
            {
                string p = AssetDatabase.GUIDToAssetPath(guid);
                if (string.Equals(Path.GetFileNameWithoutExtension(p), name, StringComparison.OrdinalIgnoreCase)) return AssetDatabase.LoadAssetAtPath<AudioClip>(p);
            }
            return null;
        }

        private static AudioConfig BuildAudio()
        {
            var c = AssetDatabase.LoadAssetAtPath<AudioConfig>(AudioPath);
            if (c == null)
            {
                c = ScriptableObject.CreateInstance<AudioConfig>();
                AssetDatabase.CreateAsset(c, AudioPath);
            }
            const string music = Root + "Audio/Music";
            const string sfx = Root + "Audio/SFX_Free";
            c.mainMenuTheme = FindClip(music, "MainMenu_Theme");
            c.gameplayTheme = FindClip(music, "Gameplay_Theme");
            c.gameplayPlaylist.Clear();
            foreach (string guid in AssetDatabase.FindAssets("t:AudioClip", new[] { music }))
            {
                var clip = AssetDatabase.LoadAssetAtPath<AudioClip>(AssetDatabase.GUIDToAssetPath(guid));
                if (clip != null && clip != c.mainMenuTheme && clip != c.gameplayTheme) c.gameplayPlaylist.Add(clip);
            }
            c.sounds.Clear();
            foreach (string guid in AssetDatabase.FindAssets("t:AudioClip", new[] { sfx }))
            {
                var clip = AssetDatabase.LoadAssetAtPath<AudioClip>(AssetDatabase.GUIDToAssetPath(guid));
                if (clip != null) c.sounds.Add(new SoundOverride { name = clip.name, clip = clip });
            }
            EditorUtility.SetDirty(c);
            return c;
        }

        private static string MusicReport(AudioConfig c)
        {
            return "Menümusik: " + (c.mainMenuTheme != null ? "deine eigene (" + c.mainMenuTheme.name + ")" : "erzeugte Harfe, bis „MainMenu_Theme“ im Ordner Audio/Music liegt")
                + "\nHofmusik: " + (c.gameplayTheme != null ? "deine eigene (" + c.gameplayTheme.name + ")" : "erzeugte Harfe, bis „Gameplay_Theme“ dort liegt")
                + "\nWeitere Lieder: " + c.gameplayPlaylist.Count + ", eigene Geräusche: " + c.sounds.Count;
        }

        // ------------------------------------------------------------------ Android

        public static void ConfigurePlayer()
        {
            NamedBuildTarget android = NamedBuildTarget.Android;
            PlayerSettings.companyName = "Heikes Maerchenhof";
            PlayerSettings.productName = "Heikes Märchenhof";
            PlayerSettings.SetApplicationIdentifier(android, "de.maerchenhof.heike");
            if (string.IsNullOrEmpty(PlayerSettings.bundleVersion) || PlayerSettings.bundleVersion == "0.1") PlayerSettings.bundleVersion = "1.0.0";
            PlayerSettings.SetScriptingBackend(android, ScriptingImplementation.IL2CPP);
            PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;
            PlayerSettings.Android.minSdkVersion = AndroidSdkVersions.AndroidApiLevel25;
            PlayerSettings.Android.targetSdkVersion = AndroidSdkVersions.AndroidApiLevelAuto;
            PlayerSettings.Android.forceInternetPermission = true;
            PlayerSettings.Android.renderOutsideSafeArea = true;
            PlayerSettings.Android.optimizedFramePacing = true;
            PlayerSettings.defaultInterfaceOrientation = UIOrientation.AutoRotation;
            PlayerSettings.allowedAutorotateToPortrait = false;
            PlayerSettings.allowedAutorotateToPortraitUpsideDown = false;
            PlayerSettings.allowedAutorotateToLandscapeLeft = true;
            PlayerSettings.allowedAutorotateToLandscapeRight = true;
            PlayerSettings.colorSpace = ColorSpace.Gamma;
            PlayerSettings.SetManagedStrippingLevel(android, ManagedStrippingLevel.Low);
            EditorUserBuildSettings.androidBuildSubtarget = MobileTextureSubtarget.ASTC;
            EditorUserBuildSettings.buildAppBundle = false;
            SetIcons(android);
            RenderPipelineAsset urp = AssetDatabase.LoadAssetAtPath<RenderPipelineAsset>("Assets/Settings/UniversalRP.asset");
            if (urp != null) GraphicsSettings.defaultRenderPipeline = urp;
        }

        private static void SetIcons(NamedBuildTarget target)
        {
            try
            {
                var legacy = AssetDatabase.LoadAssetAtPath<Texture2D>(Root + "Art/AppIcon/icon_legacy.png");
                var front = AssetDatabase.LoadAssetAtPath<Texture2D>(Root + "Art/AppIcon/icon_foreground.png");
                var back = AssetDatabase.LoadAssetAtPath<Texture2D>(Root + "Art/AppIcon/icon_background.png");
                if (legacy == null || front == null || back == null) return;
                PlayerSettings.SetIcons(NamedBuildTarget.Unknown, new[] { legacy }, IconKind.Any);
                foreach (PlatformIconKind kind in PlayerSettings.GetSupportedIconKinds(target))
                {
                    PlatformIcon[] icons = PlayerSettings.GetPlatformIcons(target, kind);
                    foreach (PlatformIcon i in icons)
                    {
                        if (i.maxLayerCount > 1) i.SetTextures(back, front);
                        else i.SetTexture(legacy);
                    }
                    PlayerSettings.SetPlatformIcons(target, kind, icons);
                }
            }
            catch (Exception e) { Debug.LogWarning("Das App-Symbol konnte nicht gesetzt werden: " + e.Message); }
        }

        // ------------------------------------------------------------------ Szenen

        private static GameObject Prefab(string folder, GameObject source)
        {
            string path = Prefabs + folder + "/" + source.name + ".prefab";
            GameObject saved = PrefabUtility.SaveAsPrefabAsset(source, path);
            UnityEngine.Object.DestroyImmediate(source);
            return saved;
        }

        private static T Spawn<T>(string folder, string name, Transform parent, params Type[] more) where T : Component
        {
            var go = new GameObject(name);
            go.AddComponent<T>();
            foreach (Type t in more) go.AddComponent(t);
            var inst = (GameObject)PrefabUtility.InstantiatePrefab(Prefab(folder, go));
            if (parent != null) inst.transform.SetParent(parent, false);
            return inst.GetComponent<T>();
        }

        private static void Window<T>(Transform canvas) where T : Component
        {
            var go = new GameObject(typeof(T).Name, typeof(RectTransform));
            go.layer = 5;
            go.AddComponent<T>();
            var inst = (GameObject)PrefabUtility.InstantiatePrefab(Prefab("UI", go));
            inst.transform.SetParent(canvas, false);
            Stretch((RectTransform)inst.transform);
        }

        private static void Stretch(RectTransform r)
        {
            r.anchorMin = Vector2.zero;
            r.anchorMax = Vector2.one;
            r.offsetMin = r.offsetMax = Vector2.zero;
            r.localScale = Vector3.one;
        }

        private static Transform Interface(bool safe)
        {
            var c = new GameObject("Oberfläche", typeof(RectTransform));
            c.layer = 5;
            var canvas = c.AddComponent<Canvas>();
            canvas.renderMode = RenderMode.ScreenSpaceOverlay;
            canvas.sortingOrder = 10;
            canvas.additionalShaderChannels = AdditionalCanvasShaderChannels.TexCoord1 | AdditionalCanvasShaderChannels.TexCoord2 | AdditionalCanvasShaderChannels.TexCoord3 | AdditionalCanvasShaderChannels.Normal | AdditionalCanvasShaderChannels.Tangent;
            var s = c.AddComponent<CanvasScaler>();
            s.uiScaleMode = CanvasScaler.ScaleMode.ScaleWithScreenSize;
            s.referenceResolution = new Vector2(1920, 1080);
            s.screenMatchMode = CanvasScaler.ScreenMatchMode.Expand;
            c.AddComponent<GraphicRaycaster>();
            var e = new GameObject("EventSystem");
            var es = e.AddComponent<EventSystem>();
            es.pixelDragThreshold = 16;
            e.AddComponent<InputSystemUIInputModule>();
            if (!safe) return c.transform;
            var area = new GameObject("Sicherer Bereich", typeof(RectTransform));
            area.layer = 5;
            area.transform.SetParent(c.transform, false);
            Stretch((RectTransform)area.transform);
            area.AddComponent<SafeAreaHandler>();
            return area.transform;
        }

        private static Camera MakeCamera()
        {
            var go = new GameObject("Kamera") { tag = "MainCamera" };
            go.transform.position = new Vector3(0f, 0f, -10f);
            var cam = go.AddComponent<Camera>();
            cam.orthographic = true;
            cam.orthographicSize = 4.6f;
            cam.clearFlags = CameraClearFlags.SolidColor;
            cam.backgroundColor = new Color(0.55f, 0.76f, 0.42f);
            cam.allowHDR = false;
            cam.allowMSAA = false;
            go.AddComponent<AudioListener>();
            return cam;
        }

        private static void Core()
        {
            var a = Spawn<AudioManager>("World", "AudioManager", null);
            var so = new SerializedObject(a);
            so.FindProperty("config").objectReferenceValue = AssetDatabase.LoadAssetAtPath<AudioConfig>(AudioPath);
            so.ApplyModifiedPropertiesWithoutUndo();
            Spawn<GameManager>("World", "GameManager", null);
            Spawn<TimeManager>("World", "TimeManager", null);
            Spawn<GitHubUpdateChecker>("World", "GitHub", null);
        }

        private static void BuildMenuScene()
        {
            Scene scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);
            Core();
            MakeCamera();
            Transform ui = Interface(false);
            Window<MainMenuUI>(ui);
            Window<SettingsUI>(ui);
            Window<DedicationLetterUI>(ui);
            Window<ConfirmPopup>(ui);
            Window<UpdatePopupUI>(ui);
            Window<FloatingFeedbackUI>(ui);
            EditorSceneManager.SaveScene(scene, MenuScene);
        }

        private static void BuildFarmScene()
        {
            Scene scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);
            Core();
            MakeCamera().gameObject.AddComponent<FarmCameraController>();
            var world = new GameObject("Welt").transform;
            Spawn<ZoneManager>("World", "Gebiete", world);
            Spawn<FarmGridManager>("World", "Hof", world);
            Spawn<VillagerController>("World", "Dorfbewohner", world);
            Spawn<BuildMode>("World", "Baumodus", world);
            Spawn<ParticleEffectsManager>("World", "Effekte", world);
            Spawn<DayNightWeatherController>("World", "Tageszeit", world);
            Spawn<AmbientLifeController>("World", "Kleines Leben", world);
            Spawn<FarmInteractionController>("World", "Steuerung", world);
            Spawn<StoryManager>("World", "Geschichte", world, typeof(RemoteContentLoader));
            Spawn<FarmSceneController>("World", "Spielablauf", world);
            Transform ui = Interface(true);
            Window<HUDController>(ui);
            Window<TutorialOverlay>(ui);
            Window<RadialActionMenu>(ui);
            Window<BuildModeUI>(ui);
            Window<FloatingFeedbackUI>(ui);
            Window<ShopUI>(ui);
            Window<BarnUI>(ui);
            Window<MillUI>(ui);
            Window<WorkshopUI>(ui);
            Window<ObjectInfoUI>(ui);
            Window<SeedPickerUI>(ui);
            Window<OrdersUI>(ui);
            Window<QuestBookUI>(ui);
            Window<FriendsUI>(ui);
            Window<HelferUI>(ui);
            Window<AngelUI>(ui);
            Window<ZoneMapUI>(ui);
            Window<GiftUI>(ui);
            Window<AdventUI>(ui);
            Window<TaleUI>(ui);
            Window<BirthdayUI>(ui);
            Window<ProfileUI>(ui);
            Window<SettingsUI>(ui);
            Window<DialogueUI>(ui);
            Window<RewardPopup>(ui);
            Window<LevelUpPopup>(ui);
            Window<WelcomeBackPopup>(ui);
            Window<LetterUI>(ui);
            Window<DedicationLetterUI>(ui);
            Window<ConfirmPopup>(ui);
            Window<UpdatePopupUI>(ui);
            EditorSceneManager.SaveScene(scene, FarmScene);
        }
    }
}
