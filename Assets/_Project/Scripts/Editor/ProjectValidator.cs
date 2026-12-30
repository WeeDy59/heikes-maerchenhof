using System.Collections.Generic;
using System.IO;
using System.Text;
using TMPro;
using UnityEditor;
using UnityEditor.Build;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.SceneManagement;

namespace HeikesMaerchenhof.EditorTools
{
    /// <summary>Prüft Bilder, Daten, Schriften, Musik, Szenen und Android-Einstellungen und berichtet verständlich.</summary>
    public static class ProjectValidator
    {
        public static List<string> Problems = new List<string>();

        public static string Run()
        {
            Problems = new List<string>();
            var ok = new List<string>();
            Art.Reset();
            Data(ok);
            Sprites(ok);
            Fonts(ok);
            Scenes(ok);
            Settings(ok);
            var b = new StringBuilder();
            foreach (string s in ok) b.Append("In Ordnung: ").Append(s).Append('\n');
            if (Problems.Count == 0) b.Append("Keine Probleme gefunden.");
            else
            {
                b.Append(Problems.Count).Append(" Hinweise:\n");
                for (int i = 0; i < Problems.Count && i < 25; i++) b.Append("– ").Append(Problems[i]).Append('\n');
            }
            return b.ToString().TrimEnd();
        }

        private static void Data(List<string> ok)
        {
            int before = Problems.Count;
            GameDatabase.EnsureLoaded();
            foreach (string f in new[] { "items", "crops", "trees", "animals", "workshops", "buildings", "decorations", "levels", "zones", "story_chapters", "friends", "diary", "events", "achievements", "customers", "side_quests", "tips", "fish", "helpers", "pets", "moments", "letters", "tales", "calendar", "github_config" })
                if (Resources.Load<TextAsset>("Data/" + f) == null) Problems.Add("Datei fehlt: Resources/Data/" + f + ".json");
            if (GameDatabase.Story.chapters.Count < 48) Problems.Add("Die Geschichte ist nicht vollständig geladen.");
            foreach (ChapterData c in GameDatabase.Story.chapters)
                foreach (QuestData q in c.quests)
                    if (q.goals.Count == 0 || q.start.Count == 0 || q.done.Count == 0) Problems.Add("Aufgabe unvollständig: " + q.id);
            if (Problems.Count == before) ok.Add("Spieldaten (" + GameDatabase.Story.chapters.Count + " Kapitel, " + GameDatabase.Items.items.Count + " Waren)");
        }

        private static void Need(string key) { if (!Art.Has(key)) Problems.Add("Bild fehlt: " + key); }

        private static void Sprites(List<string> ok)
        {
            int before = Problems.Count;
            var lib = Resources.Load<SpriteLibrary>(SpriteLibrary.ResourcePath);
            if (lib == null) { Problems.Add("Bitte zuerst „1. Generate Complete Game“ ausführen."); return; }
            foreach (ItemData i in GameDatabase.Items.items) Need("item_" + i.id);
            foreach (CropData c in GameDatabase.Crops.crops) for (int s = 0; s < 4; s++) Need("crop_" + c.id + "_" + s);
            foreach (BuildDef d in BuildCatalog.All)
            {
                Need(BuildCatalog.SpriteKey(d));
                Need(BuildCatalog.SpriteKey(d, new PlacedObject { id = d.Id, rotated = d.Rotatable, level = 3, ready = 1 }));
            }
            foreach (ZoneData z in GameDatabase.Zones.zones) Need("zone_" + z.id);
            for (int i = 0; i < 6; i++) { Need("wild_" + i); Need("wild_schnee_" + i); Need("wild_fee_" + i); }
            foreach (string k in new[] { "bld_sonnenhaus", "bld_riesenbaum", "bld_schneehuette", "bld_apfelhaus", "bld_fischerhaus", "bld_fischerhaus_alt", "bld_feenbaum", "bld_feenbaum_alt", "karte", "karte2", "menu", "menu_winter" }) Need(k);
            foreach (string who in new[] { "heike", "heike_hut", "fridolin", "berta", "flora", "jonas", "clara", "lotte", "hinnerk", "aurelius", "rosalie", "mathilde", "pauline", "enno", "fiete", "linnea", "puenktchen" })
                foreach (string mood in new[] { "froehlich", "neugierig", "geruehrt", "stolz", "ueberrascht" }) Need("portrait_" + who + "_" + mood);
            foreach (HelperData h in GameDatabase.Helpers.helpers)
            {
                foreach (string mood in new[] { "froehlich", "neugierig", "stolz" }) Need("portrait_" + h.id + "_" + mood);
                foreach (string pose in new[] { "0", "1", "2", "w0", "w1", "w2", "w3" }) Need("npc_" + h.id + "_" + pose);
                // Jeder Helfer braucht nur die Bilder zu dem, was er auch kann (siehe HelperCrew.Pose).
                foreach (string skill in h.skills)
                    foreach (string work in skill == "saeen" || skill == "giessen" ? new[] { skill } : skill == "tiere" ? new[] { "streicheln", "ernten" } : new[] { "ernten" })
                        for (int f = 0; f < 2; f++) Need("npc_" + h.id + "_" + work + "_" + f);
            }
            foreach (PetData p in GameDatabase.Pets.pets) for (int f = 0; f < 6; f++) Need("ani_" + p.id + "_" + f);
            foreach (FishData f in GameDatabase.Fish.fish) Need("item_" + f.id);
            foreach (string k in new[] { "angelbach", "angelsee", "angelmeer", "item_steg", "item_pose", "item_helfer", "heike_angeln_0", "heike_angeln_3", "heike_hut_angeln_0", "heike_hut_angeln_3" }) Need(k);
            foreach (SpriteSpec s in StorybookSpriteGenerator.AllSpecs) Need(s.Key);
            if (lib.windMaterial == null || lib.shimmerMaterial == null || lib.waterMaterial == null) Problems.Add("Ein Material fehlt in der Bildbibliothek.");
            if (Problems.Count == before) ok.Add("Bilder (" + lib.keys.Count + ")");
        }

        private static void Fonts(List<string> ok)
        {
            int before = Problems.Count;
            foreach (TMP_FontAsset f in new[] { Art.Headline, Art.Body })
            {
                if (f == null) { Problems.Add("Eine Schrift fehlt."); continue; }
                foreach (char c in "äöüÄÖÜß„“–!?€") if (!f.HasCharacter(c, true, true)) Problems.Add("Zeichen „" + c + "“ fehlt in " + f.name);
            }
            if (Problems.Count == before) ok.Add("Schriften mit Umlauten");
        }

        private static void Scenes(List<string> ok)
        {
            int before = Problems.Count;
            string[] paths = { CompleteProjectSetupEditor.MenuScene, CompleteProjectSetupEditor.FarmScene };
            for (int i = 0; i < paths.Length; i++)
            {
                if (!File.Exists(paths[i])) { Problems.Add("Szene fehlt: " + paths[i]); continue; }
                if (EditorBuildSettings.scenes.Length <= i || EditorBuildSettings.scenes[i].path != paths[i]) Problems.Add("Szene steht nicht an der richtigen Stelle der Build-Liste: " + paths[i]);
                Scene open = SceneManager.GetSceneByPath(paths[i]);
                bool wasOpen = open.isLoaded;
                if (!wasOpen) open = EditorSceneManager.OpenScene(paths[i], OpenSceneMode.Additive);
                foreach (GameObject root in open.GetRootGameObjects())
                    foreach (Transform t in root.GetComponentsInChildren<Transform>(true))
                        if (GameObjectUtility.GetMonoBehavioursWithMissingScriptCount(t.gameObject) > 0) Problems.Add("Fehlendes Skript an „" + t.name + "“ in " + open.name);
                if (!wasOpen) EditorSceneManager.CloseScene(open, true);
            }
            if (Problems.Count == before) ok.Add("Szenen MainMenu und FarmGameplay");
        }

        private static void Settings(List<string> ok)
        {
            int before = Problems.Count;
            NamedBuildTarget a = NamedBuildTarget.Android;
            if (PlayerSettings.GetScriptingBackend(a) != ScriptingImplementation.IL2CPP) Problems.Add("Scripting Backend ist nicht IL2CPP.");
            if (PlayerSettings.Android.targetArchitectures != AndroidArchitecture.ARM64) Problems.Add("Zielarchitektur ist nicht ARM64.");
            if ((int)PlayerSettings.Android.minSdkVersion < 25) Problems.Add("Die niedrigste Android-Version sollte API 25 sein (Mindestwert von Unity 6.3).");
            if (!PlayerSettings.Android.forceInternetPermission) Problems.Add("Die Internet-Berechtigung für Updates fehlt.");
            if (PlayerSettings.allowedAutorotateToPortrait) Problems.Add("Hochformat ist noch erlaubt.");
            if (UnityEngine.Rendering.GraphicsSettings.defaultRenderPipeline == null) Problems.Add("Die Universal Render Pipeline ist nicht eingestellt.");
            if (!BuildPipeline.IsBuildTargetSupported(BuildTargetGroup.Android, BuildTarget.Android)) Problems.Add("Android Build Support ist in diesem Unity nicht installiert (Unity Hub, Installs, Add modules).");
            if (Problems.Count == before) ok.Add("Android-Einstellungen (Version " + PlayerSettings.bundleVersion + ")");
        }
    }
}
