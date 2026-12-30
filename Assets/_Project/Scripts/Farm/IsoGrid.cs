using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>
    /// Das schräge Rautenraster des Hofes (2:1-Isometrie). Rasterachse x läuft nach rechts unten, y nach rechts oben.
    /// </summary>
    public static class IsoGrid
    {
        public const float SX = 0.7071068f, SY = 0.3535534f;
        public const float Left = -12f, Right = 12f, Bottom = -7.6f;
        public const int Columns = 4, Rows = 3;
        public const int Min = -18, Max = 18;

        public static float Top(int zone) { return zone == 5 || zone == 11 ? 3.75f : 4.4f; }

        public static Vector2 ToWorld(float gx, float gy) { return new Vector2((gx + gy) * SX, (gy - gx) * SY); }

        public static void ToCell(Vector2 world, out int gx, out int gy)
        {
            Vector2 g = ToGrid(world);
            gx = Mathf.RoundToInt(g.x);
            gy = Mathf.RoundToInt(g.y);
        }

        public static Vector2 ToGrid(Vector2 world)
        {
            float a = world.x / SX;
            float b = world.y / SY;
            return new Vector2((a - b) * 0.5f, (a + b) * 0.5f);
        }

        public static Vector2 Center(int gx, int gy, int w, int h) { return ToWorld(gx + (w - 1) * 0.5f, gy + (h - 1) * 0.5f); }

        public static bool InField(int zone, int gx, int gy)
        {
            Vector2 p = ToWorld(gx, gy);
            return p.x > Left + 0.3f && p.x < Right - 0.3f && p.y > Bottom + 0.1f && p.y < Top(zone) - 0.15f;
        }

        /// <summary>Nummer des Landstücks (0–11, von unten links nach oben rechts) oder −1.</summary>
        public static int Parcel(int gx, int gy)
        {
            Vector2 p = ToWorld(gx, gy);
            int c = Mathf.FloorToInt((p.x - Left) / (Right - Left) * Columns);
            int r = Mathf.FloorToInt((p.y - Bottom) / 12f * Rows);
            if (c < 0 || c >= Columns || r < 0 || r >= Rows) return -1;
            return r * Columns + c;
        }

        public static Vector2 ParcelCenter(int parcel)
        {
            int c = parcel % Columns;
            int r = parcel / Columns;
            return new Vector2(Left + (c + 0.5f) * 6f, Bottom + (r + 0.5f) * 4f);
        }

        /// <summary>Reihenfolge beim Zeichnen: weiter vorn (unten) liegt oben.</summary>
        public static int SortOrder(float worldY) { return -Mathf.RoundToInt(worldY * 100f) * 10; }
    }
}
