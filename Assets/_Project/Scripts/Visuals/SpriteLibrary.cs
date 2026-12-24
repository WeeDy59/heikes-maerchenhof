using System.Collections.Generic;
using TMPro;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>
    /// Verzeichnis aller Bilder, Schriften und Materialien. Der Editor-Generator füllt es; Bilder aus
    /// Art/Overrides und Art/External_Free ersetzen dabei automatisch gleichnamige Originale.
    /// </summary>
    public class SpriteLibrary : ScriptableObject
    {
        public const string ResourcePath = "SpriteLibrary";
        public List<string> keys = new List<string>();
        public List<Sprite> sprites = new List<Sprite>();
        public TMP_FontAsset headlineFont;
        public TMP_FontAsset bodyFont;
        public Material windMaterial;
        public Material shimmerMaterial;
        public Material waterMaterial;
    }

    /// <summary>Bequemer Zugriff auf die Bibliothek mit gemalter Rückfallebene.</summary>
    public static class Art
    {
        private static Dictionary<string, Sprite> map;
        private static SpriteLibrary library;
        private static readonly HashSet<string> missing = new HashSet<string>();

        public static SpriteLibrary Library { get { Ensure(); return library; } }

        private static void Ensure()
        {
            if (map != null) return;
            map = new Dictionary<string, Sprite>();
            library = Resources.Load<SpriteLibrary>(SpriteLibrary.ResourcePath);
            if (library == null) return;
            int n = Mathf.Min(library.keys.Count, library.sprites.Count);
            for (int i = 0; i < n; i++) if (library.sprites[i] != null) map[library.keys[i]] = library.sprites[i];
        }

        public static void Reset() { map = null; library = null; missing.Clear(); }

        public static bool Has(string key) { Ensure(); return key != null && map.ContainsKey(key); }

        public static Sprite Get(string key)
        {
            if (string.IsNullOrEmpty(key)) return null;
            Ensure();
            Sprite s;
            if (map.TryGetValue(key, out s)) return s;
            s = StorybookSpriteGenerator.CreateRuntimeSprite(key);
            if (s != null) { map[key] = s; return s; }
            if (missing.Add(key)) Debug.LogWarning("Bild nicht gefunden: " + key);
            return null;
        }

        public static TMP_FontAsset Headline { get { Ensure(); return library != null && library.headlineFont != null ? library.headlineFont : TMP_Settings.defaultFontAsset; } }
        public static TMP_FontAsset Body { get { Ensure(); return library != null && library.bodyFont != null ? library.bodyFont : TMP_Settings.defaultFontAsset; } }
        public static Material Wind { get { Ensure(); return library != null ? library.windMaterial : null; } }
        public static Material Shimmer { get { Ensure(); return library != null ? library.shimmerMaterial : null; } }
        public static Material Water { get { Ensure(); return library != null ? library.waterMaterial : null; } }

        public static string ItemSprite(string id)
        {
            switch (id)
            {
                case "taler": return "icon_taler";
                case "stars": return "icon_stern";
                case "ep": return "icon_ep";
                default: return "item_" + id;
            }
        }
    }
}
