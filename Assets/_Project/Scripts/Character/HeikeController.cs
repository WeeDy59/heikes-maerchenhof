using System;
using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Heike läuft zu angetippten Dingen und erledigt ihre Aufgaben der Reihe nach – beim Wischen im Laufschritt.</summary>
    public class HeikeController : MonoBehaviour
    {
        public static HeikeController Instance { get; private set; }

        private class Job
        {
            public Vector2 Target;
            public HeikePose Pose;
            public float Duration;
            public Action Do;
            public int Uid;
            public float Face;
        }

        private readonly List<Job> jobs = new List<Job>();
        private readonly List<Vector2> path = new List<Vector2>();
        private HeikeAnimator animator;
        private float busy;
        private float joy;
        private Job current;
        private Vector2? later;

        private void Awake()
        {
            Instance = this;
            animator = GetComponent<HeikeAnimator>();
        }

        private void OnEnable() { EventBus.LevelUp += OnLevelUp; }
        private void OnDisable() { EventBus.LevelUp -= OnLevelUp; }
        private void OnDestroy() { if (Instance == this) Instance = null; }
        private void OnLevelUp(int level) { joy = 2.4f; }

        public bool Busy { get { return jobs.Count > 0 || current != null; } }

        /// <summary>Neue Aufgabe anhängen. Dieselbe Aufgabe am selben Ding wird nicht doppelt eingereiht.</summary>
        public void Enqueue(PlacedObject o, HeikePose pose, Action action)
        {
            if (current != null && current.Uid == o.uid && current.Pose == pose) return;
            foreach (Job j in jobs) if (j.Uid == o.uid && j.Pose == pose) return;
            jobs.Add(new Job { Target = StandSpot(o, transform.position), Pose = pose, Duration = 0.42f, Do = action, Uid = o.uid, Face = FarmGridManager.WorldOf(o).x });
        }

        /// <summary>Heike geht zu der angetippten Stelle. Hat sie noch zu tun, macht sie das vorher fertig.</summary>
        public void WalkTo(Vector2 target)
        {
            int zone = GameManager.Save.currentZone;
            target.x = Mathf.Clamp(target.x, -11.5f, 11.5f);
            target.y = Mathf.Clamp(target.y, -7.3f, IsoGrid.Top(zone) + 0.65f);
            if (Busy) { later = target; return; }
            joy = 0f;
            Route(transform.position, target, path);
        }

        /// <summary>Heike geht zu einem Haus, Stall oder Beet, ohne dort schon etwas zu tun.</summary>
        public void Approach(PlacedObject o) { WalkTo(StandSpot(o, transform.position)); }

        public void ClearJobs() { jobs.Clear(); path.Clear(); current = null; busy = 0f; later = null; }

        public void Teleport(Vector2 p)
        {
            ClearJobs();
            transform.position = new Vector3(p.x, p.y, 0f);
        }

        /// <summary>Platz direkt neben dem Ding: bei Beeten daneben, bei Gebäuden davor.</summary>
        public static Vector2 StandSpot(PlacedObject o, Vector2 from)
        {
            BuildDef d = BuildCatalog.Get(o.id);
            Vector2 c = FarmGridManager.WorldOf(o);
            if (d.Flat) return c + new Vector2(from.x < c.x ? -0.34f : 0.34f, 0.02f);
            int w, h;
            BuildCatalog.Size(d, o.rotated, out w, out h);
            float best = float.MaxValue;
            Vector2 spot = c + new Vector2(0f, -(w + h) * 0.18f - 0.15f);
            for (int x = -1; x <= w; x++)
            {
                for (int y = -1; y <= h; y++)
                {
                    bool edge = x == -1 || y == -1 || x == w || y == h;
                    if (!edge || !Walkable(o.gx + x, o.gy + y)) continue;
                    Vector2 p = IsoGrid.ToWorld(o.gx + x, o.gy + y);
                    float score = (p - from).sqrMagnitude + (p.y > c.y ? 6f : 0f);
                    if (score < best) { best = score; spot = p; }
                }
            }
            return spot;
        }

        private static bool Walkable(int gx, int gy)
        {
            int zone = GameManager.Save.currentZone;
            if (!IsoGrid.InField(zone, gx, gy) || !ZoneManager.IsParcelFree(zone, IsoGrid.Parcel(gx, gy))) return false;
            PlacedObject o = FarmGridManager.At(zone, gx, gy);
            return o == null || BuildCatalog.Get(o.id).Flat;
        }

        private void Update()
        {
            if (!GameManager.Ready) return;
            float dt = Time.deltaTime;
            if (joy > 0f && jobs.Count == 0 && current == null)
            {
                joy -= dt;
                animator.Set(HeikePose.Joy);
                return;
            }
            float hurry = jobs.Count > 1 ? Mathf.Min(4.5f, 1.6f + jobs.Count * 0.35f) : 1f;
            if (busy > 0f)
            {
                busy -= dt * hurry;
                if (busy <= 0f && current != null)
                {
                    Job done = current;
                    current = null;
                    if (done.Do != null) done.Do();
                }
                return;
            }
            if (current == null && jobs.Count > 0)
            {
                current = jobs[0];
                jobs.RemoveAt(0);
                Route(transform.position, current.Target, path);
            }
            if (path.Count > 0)
            {
                Vector2 p = transform.position;
                Vector2 d = path[0] - p;
                float step = 2.7f * hurry * dt;
                if (d.magnitude <= step)
                {
                    transform.position = new Vector3(path[0].x, path[0].y, 0f);
                    path.RemoveAt(0);
                }
                else
                {
                    p += d.normalized * step;
                    transform.position = new Vector3(p.x, p.y, 0f);
                    animator.Back = d.y > Mathf.Abs(d.x) * 0.35f;
                    if (Mathf.Abs(d.x) > 0.02f) animator.FaceRight = d.x > 0f;
                }
                animator.WalkSpeed = Mathf.Min(2.2f, hurry);
                animator.Set(HeikePose.Walk);
                return;
            }
            if (current == null && later != null)
            {
                Vector2 target = later.Value;
                later = null;
                WalkTo(target);
                return;
            }
            if (current != null)
            {
                animator.Back = false;
                if (Mathf.Abs(current.Face - transform.position.x) > 0.05f) animator.FaceRight = current.Face > transform.position.x;
                animator.Set(current.Pose);
                busy = current.Duration;
                return;
            }
            animator.Back = false;
            animator.Set(HeikePose.Idle);
        }

        // ------------------------------------------------------------------ Wegsuche

        /// <summary>Der Dorfweg am oberen Rand der Wiese.</summary>
        private static bool Road(int gx, int gy)
        {
            Vector2 p = IsoGrid.ToWorld(gx, gy);
            float top = IsoGrid.Top(GameManager.Save.currentZone);
            return p.y > top - 0.35f && p.y < top + 1.1f && Mathf.Abs(p.x) < 12.2f;
        }

        private static bool Passable(int gx, int gy, bool wild)
        {
            if (Walkable(gx, gy) || Road(gx, gy)) return true;
            int zone = GameManager.Save.currentZone;
            return wild && IsoGrid.InField(zone, gx, gy) && FarmGridManager.At(zone, gx, gy) == null;
        }

        /// <summary>Weg über freies Land; auch Helfer, Hund und Katze laufen so um Häuser und Zäune herum.</summary>
        public static void Route(Vector2 from, Vector2 to, List<Vector2> path)
        {
            path.Clear();
            int sx, sy, tx, ty;
            IsoGrid.ToCell(from, out sx, out sy);
            IsoGrid.ToCell(to, out tx, out ty);
            if (sx == tx && sy == ty) { path.Add(to); return; }
            if (Index(sx, sy) < 0 || Index(tx, ty) < 0) { path.Add(to); return; }
            // Zum Dorfweg und zurück darf Heike sich notfalls durchs Gebüsch schlagen, sonst bleibt sie auf freiem Land.
            bool shortcut = Road(tx, ty) || !Walkable(sx, sy);
            if (!Search(sx, sy, tx, ty, to, false, !shortcut, path)) Search(sx, sy, tx, ty, to, true, true, path);
        }

        private static bool Search(int sx, int sy, int tx, int ty, Vector2 to, bool wild, bool settle, List<Vector2> path)
        {
            var came = new int[Cells * Cells];
            for (int i = 0; i < came.Length; i++) came[i] = -1;
            var queue = new Queue<int>();
            int start = Index(sx, sy);
            int goal = Index(tx, ty);
            came[start] = start;
            queue.Enqueue(start);
            int nearest = start;
            float shortest = float.MaxValue;
            bool found = false;
            while (queue.Count > 0)
            {
                int c = queue.Dequeue();
                if (c == goal) { found = true; break; }
                int cx = c % Cells + IsoGrid.Min;
                int cy = c / Cells + IsoGrid.Min;
                float left = (IsoGrid.ToWorld(cx, cy) - to).sqrMagnitude;
                if (left < shortest && (c == start || Walkable(cx, cy) || Road(cx, cy))) { shortest = left; nearest = c; }
                for (int k = 0; k < 8; k++)
                {
                    int nx = cx + DX[k];
                    int ny = cy + DY[k];
                    int n = Index(nx, ny);
                    if (n < 0 || came[n] >= 0 || !Passable(nx, ny, wild)) continue;
                    if (k >= 4 && (!Passable(nx, cy, wild) || !Passable(cx, ny, wild))) continue;
                    came[n] = c;
                    queue.Enqueue(n);
                }
            }
            if (!found && !settle) return false;
            // Führt kein Weg ganz hin, bleibt Heike an der nächstgelegenen freien Stelle stehen.
            bool exact = found && (Walkable(tx, ty) || Road(tx, ty));
            if (!exact) goal = nearest;
            if (goal == start) return true;
            var back = new List<Vector2>();
            for (int c = goal; c != start; c = came[c]) back.Add(IsoGrid.ToWorld(c % Cells + IsoGrid.Min, c / Cells + IsoGrid.Min));
            back.Reverse();
            if (exact) back[back.Count - 1] = to;
            path.AddRange(back);
            return true;
        }

        private const int Cells = IsoGrid.Max - IsoGrid.Min + 1;
        private static readonly int[] DX = { 1, -1, 0, 0, 1, 1, -1, -1 };
        private static readonly int[] DY = { 0, 0, 1, -1, 1, -1, 1, -1 };

        private static int Index(int x, int y)
        {
            x -= IsoGrid.Min;
            y -= IsoGrid.Min;
            return x < 0 || y < 0 || x >= Cells || y >= Cells ? -1 : y * Cells + x;
        }
    }
}
