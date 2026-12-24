using System;
using System.Collections.Generic;
using System.IO;
using UnityEditor;
using UnityEngine;

namespace HeikesMaerchenhof.EditorTools
{
    [Serializable] public class ArtEntry { public string key; public float ppu, px, py; }
    [Serializable] public class ArtTable { public List<ArtEntry> sprites = new List<ArtEntry>(); }

    /// <summary>
    /// Stellt jedes Bild und Musikstück beim Import richtig ein: Ankerpunkt, Maßstab, Rahmenbreiten und
    /// ASTC-Kompression für Android. So genügt es, Dateien einfach in die Ordner zu legen.
    /// </summary>
    public class ArtImportSettings : AssetPostprocessor
    {
        public const string Art = "Assets/_Project/Art/";
        private static Dictionary<string, ArtEntry> table;

        public static Dictionary<string, ArtEntry> Table
        {
            get
            {
                if (table != null) return table;
                table = new Dictionary<string, ArtEntry>();
                string file = Art + "World/sprites.json";
                if (File.Exists(file))
                    foreach (ArtEntry e in JsonUtility.FromJson<ArtTable>(File.ReadAllText(file)).sprites) table[e.key] = e;
                return table;
            }
        }

        public override uint GetVersion() { return 3; }

        private void OnPreprocessTexture()
        {
            if (assetPath.StartsWith(Art)) Apply((TextureImporter)assetImporter, assetPath);
        }

        private void OnPreprocessAudio()
        {
            if (assetPath.StartsWith("Assets/_Project/Audio/")) Apply((AudioImporter)assetImporter, assetPath);
        }

        public static void Apply(TextureImporter t, string path)
        {
            string key = Path.GetFileNameWithoutExtension(path);
            if (path.StartsWith(Art + "AppIcon/"))
            {
                t.textureType = TextureImporterType.Default;
                t.npotScale = TextureImporterNPOTScale.None;
                t.mipmapEnabled = false;
                t.alphaIsTransparency = true;
                t.textureCompression = TextureImporterCompression.Uncompressed;
                return;
            }
            float ppu = 100f;
            var pivot = new Vector2(0.5f, 0.5f);
            Vector4 border = Vector4.zero;
            ArtEntry e;
            SpriteSpec spec;
            if (Table.TryGetValue(key, out e)) { ppu = e.ppu; pivot = new Vector2(e.px, e.py); }
            else if (StorybookSpriteGenerator.TryGetSpec(key, out spec)) { ppu = spec.PixelsPerUnit; pivot = spec.Pivot; border = spec.Border; }

            // Eigene Bilder dürfen eine andere Auflösung haben: Der Maßstab wird aus dem Original übernommen.
            bool custom = path.StartsWith(Art + "Overrides/") || path.StartsWith(Art + "External_Free/");
            if (custom)
            {
                int w, h;
                t.GetSourceTextureWidthAndHeight(out w, out h);
                int original = OriginalWidth(key);
                if (original > 0 && w > 0) { ppu = ppu * w / original; border = border * (w / (float)original); }
            }
            t.textureType = TextureImporterType.Sprite;
            t.spriteImportMode = SpriteImportMode.Single;
            t.mipmapEnabled = false;
            t.alphaIsTransparency = true;
            t.wrapMode = TextureWrapMode.Clamp;
            t.filterMode = FilterMode.Bilinear;
            t.maxTextureSize = 4096;
            var s = new TextureImporterSettings();
            t.ReadTextureSettings(s);
            s.spriteAlignment = (int)SpriteAlignment.Custom;
            s.spritePivot = pivot;
            s.spritePixelsPerUnit = ppu;
            s.spriteBorder = border;
            s.spriteMeshType = border.sqrMagnitude > 0f || key.StartsWith("zone_") || key.StartsWith("ui_") ? SpriteMeshType.FullRect : SpriteMeshType.Tight;
            s.spriteExtrude = 1;
            s.spriteGenerateFallbackPhysicsShape = false;
            t.SetTextureSettings(s);
            var a = t.GetPlatformTextureSettings("Android");
            a.overridden = true;
            a.maxTextureSize = 4096;
            // Oberfläche gestochen scharf, große Landschaften sparsam: gut für Speicher und Tempo auf dem Handy.
            a.format = key.StartsWith("ui_") || key.StartsWith("icon_") ? TextureImporterFormat.ASTC_4x4 : key.StartsWith("zone_") ? TextureImporterFormat.ASTC_6x6 : TextureImporterFormat.ASTC_5x5;
            t.SetPlatformTextureSettings(a);
        }

        private static int OriginalWidth(string key)
        {
            SpriteSpec spec;
            if (StorybookSpriteGenerator.TryGetSpec(key, out spec)) return spec.W;
            foreach (string guid in AssetDatabase.FindAssets(key + " t:Texture2D", new[] { Art + "World" }))
            {
                string p = AssetDatabase.GUIDToAssetPath(guid);
                if (Path.GetFileNameWithoutExtension(p) != key) continue;
                var tex = AssetDatabase.LoadAssetAtPath<Texture2D>(p);
                return tex != null ? tex.width : 0;
            }
            return 0;
        }

        public static void Apply(AudioImporter a, string path)
        {
            bool music = path.StartsWith("Assets/_Project/Audio/Music/");
            AudioImporterSampleSettings s = a.defaultSampleSettings;
            s.loadType = music ? AudioClipLoadType.Streaming : AudioClipLoadType.DecompressOnLoad;
            s.compressionFormat = AudioCompressionFormat.Vorbis;
            s.quality = 0.70f;
            s.preloadAudioData = !music;
            a.defaultSampleSettings = s;
            a.SetOverrideSampleSettings("Android", s);
            a.loadInBackground = music;
            a.forceToMono = !music;
        }
    }
}
