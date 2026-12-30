using System.Collections.Generic;

namespace HeikesMaerchenhof
{
    public enum BuildKind { Plot, Tree, Stable, Workshop, Building, Decoration, Obstacle }

    /// <summary>Alles, was auf dem Hof stehen kann, in einer gemeinsamen Beschreibung.</summary>
    public class BuildDef
    {
        public string Id, Key, Name, Text, Season = "";
        public BuildKind Kind;
        public int Level = 1, Cost, Stars, W = 1, H = 1, Max = 999, Charm;
        public bool Buyable = true, Rotatable, Flat;
    }

    /// <summary>
    /// Bau-Katalog. Kennungen: plot_1x1, baum_apfelbaum, stall_huhn, ws_baeckerei, muehle, scheune, deko_laterne, obst_stein …
    /// </summary>
    public static class BuildCatalog
    {
        private static Dictionary<string, BuildDef> map;
        private static readonly List<BuildDef> all = new List<BuildDef>();

        public static List<BuildDef> All { get { Ensure(); return all; } }

        public static BuildDef Get(string id)
        {
            Ensure();
            BuildDef d;
            return id != null && map.TryGetValue(id, out d) ? d : null;
        }

        private static BuildDef Add(BuildDef d) { map[d.Id] = d; all.Add(d); return d; }

        private static void Ensure()
        {
            if (map != null) return;
            GameDatabase.EnsureLoaded();
            map = new Dictionary<string, BuildDef>();
            all.Clear();
            Add(new BuildDef { Id = "plot_1x1", Name = "Kleines Beet", Text = "Ein Feld für vier Früchte. Gibt pro Platz den größten Ertrag.", Kind = BuildKind.Plot, Cost = 10, Flat = true });
            Add(new BuildDef { Id = "plot_1x2", Name = "Langes Beet", Text = "Zwei Felder mit einem Fingertipp versorgt.", Kind = BuildKind.Plot, Cost = 18, H = 2, Rotatable = true, Flat = true, Level = 2 });
            Add(new BuildDef { Id = "plot_2x2", Name = "Großes Beet", Text = "Vier Felder auf einmal. Spart Wege und Saatgut.", Kind = BuildKind.Plot, Cost = 34, W = 2, H = 2, Flat = true, Level = 3 });
            foreach (TreeData t in GameDatabase.Trees.trees)
                Add(new BuildDef { Id = "baum_" + t.id, Key = t.id, Name = t.name, Text = t.text, Kind = BuildKind.Tree, Level = t.level, Cost = t.cost });
            foreach (AnimalData a in GameDatabase.Animals.animals)
                Add(new BuildDef { Id = "stall_" + a.id, Key = a.id, Name = a.stable, Text = a.text, Kind = BuildKind.Stable, Level = a.level, Cost = a.cost, W = 3, H = 3, Max = 4 });
            foreach (WorkshopData w in GameDatabase.Workshops.workshops)
                Add(new BuildDef { Id = w.id, Key = w.id, Name = w.name, Text = w.text, Kind = BuildKind.Workshop, Level = w.level, Cost = w.cost, W = w.id == "muehle" ? 2 : 3, H = w.id == "muehle" ? 2 : 3, Max = 1 });
            foreach (BuildingData b in GameDatabase.Buildings.buildings)
            {
                if (map.ContainsKey(b.id)) continue;
                Add(new BuildDef { Id = b.id, Key = b.id, Name = b.name, Text = b.text, Kind = BuildKind.Building, Level = b.level, Cost = b.cost, W = b.w, H = b.h, Max = b.max, Buyable = b.buyable });
            }
            foreach (DecorationData d in GameDatabase.Decorations.decorations)
                Add(new BuildDef { Id = "deko_" + d.id, Key = d.id, Name = d.name, Text = d.text, Kind = BuildKind.Decoration, Level = d.level, Cost = d.cost, Stars = d.stars, W = d.size, H = d.size, Charm = d.charm, Season = d.season, Buyable = d.season != "tag", Rotatable = d.rotatable, Flat = d.path });
            Add(new BuildDef { Id = "obst_unkraut", Name = "Wildes Unkraut", Text = "Zupf, zupf – und schon ist Platz.", Kind = BuildKind.Obstacle, Cost = 4, Buyable = false });
            Add(new BuildDef { Id = "obst_stein", Name = "Moosstein", Text = "Schwer, rund und überraschend freundlich.", Kind = BuildKind.Obstacle, Cost = 10, Buyable = false });
            Add(new BuildDef { Id = "obst_stumpf", Name = "Alter Baumstumpf", Text = "Hier saß bestimmt schon mancher Zwerg.", Kind = BuildKind.Obstacle, Cost = 16, Buyable = false });
            Add(new BuildDef { Id = ForageSystem.Id, Name = "Fundstelle", Text = "Hier wächst etwas Gutes, ganz ohne dein Zutun.", Kind = BuildKind.Obstacle, Buyable = false });
        }

        /// <summary>Bild eines Dings in seinem aktuellen Zustand.</summary>
        public static string SpriteKey(BuildDef d, PlacedObject o = null)
        {
            bool rot = o != null && o.rotated;
            switch (d.Kind)
            {
                case BuildKind.Plot:
                    string size = d.Id == "plot_1x2" && rot ? "plot_2x1" : d.Id;
                    return o != null && (o.watered || TimeManager.Instance != null && TimeManager.Instance.Raining) ? size + "_wet" : size;
                case BuildKind.Tree: return "tree_" + d.Key + (o != null && (o.ready == 0 || o.ready > GameTime.Now) ? "_0" : "_1");
                case BuildKind.Stable: return "st_" + d.Key;
                case BuildKind.Workshop: return d.Id == "muehle" ? "bld_windmill" : d.Id;
                case BuildKind.Decoration: return "deco_" + d.Key + (d.Rotatable && rot ? "_y" : "");
                case BuildKind.Building:
                    switch (d.Id)
                    {
                        case "haus": int lv = o == null ? 1 : o.level; return lv >= 3 ? "bld_haus_3" : lv == 2 ? "bld_farmhouse" : "bld_haus_1";
                        case "brunnen": return GameManager.Ready && GameManager.Save.repairs.Contains("brunnen") ? "bld_well" : "bld_well_alt";
                        case "scheune": return "bld_barn";
                        case "stand": return "bld_stand";
                        case "markt": return "bld_market";
                        case "kompost": return "bld_compost";
                        default: return "bld_silo";
                    }
                default: return d.Id;
            }
        }

        public static void Size(BuildDef d, bool rotated, out int w, out int h)
        {
            w = rotated ? d.H : d.W;
            h = rotated ? d.W : d.H;
        }
    }
}
