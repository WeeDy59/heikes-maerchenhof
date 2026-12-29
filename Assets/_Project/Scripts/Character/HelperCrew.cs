using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Zeigt die eingestellten Helfer auf dem Hof: Sie laufen von Beet zu Beet, arbeiten sichtbar und machen auch mal Pause.</summary>
    public class HelperCrew : MonoBehaviour
    {
        private class Figure
        {
            public HelperState State;
            public HelperData Kind;
            public SpriteRenderer Body, Mark;
            public readonly List<Vector2> Path = new List<Vector2>();
            public HelperSystem.Job Job;
            public float Time, Rest, Work;
            public bool Right, Paid;
        }

        public static HelperCrew Instance { get; private set; }
        private readonly List<Figure> crew = new List<Figure>();
        private readonly HashSet<int> taken = new HashSet<int>();
        private float tick;

        private void Awake() { Instance = this; }
        private void OnDestroy() { if (Instance == this) Instance = null; }
        private void OnEnable() { EventBus.ZoneChanged += OnZone; }
        private void OnDisable() { EventBus.ZoneChanged -= OnZone; }

        private void OnZone(int zone)
        {
            foreach (Figure f in crew) Destroy(f.Body.gameObject);
            crew.Clear();
            taken.Clear();
            tick = 0f;
        }

        private static Vector2 RoadSpot()
        {
            float x = Random.Range(-9f, 9f);
            return new Vector2(x, IsoGrid.Top(GameManager.Save.currentZone) + 0.25f);
        }

        private static Vector2 Stroll()
        {
            for (int i = 0; i < 8; i++)
            {
                Vector2 p = IsoGrid.ParcelCenter(Random.Range(0, IsoGrid.Columns * IsoGrid.Rows)) + new Vector2(Random.Range(-2.4f, 2.4f), Random.Range(-1.4f, 1.4f));
                int gx, gy;
                IsoGrid.ToCell(p, out gx, out gy);
                int zone = GameManager.Save.currentZone;
                if (IsoGrid.InField(zone, gx, gy) && ZoneManager.IsParcelFree(zone, IsoGrid.Parcel(gx, gy)) && FarmGridManager.At(zone, gx, gy) == null) return p;
            }
            return RoadSpot();
        }

        private void Sync()
        {
            foreach (HelperState s in GameManager.Save.helpers)
            {
                if (crew.Exists(f => f.State == s)) continue;
                var go = new GameObject("npc_" + s.id);
                go.transform.SetParent(transform, false);
                var f = new Figure { State = s, Kind = GameDatabase.Helper(s.id), Body = go.AddComponent<SpriteRenderer>(), Time = Random.value * 9f, Rest = Random.Range(0.5f, 2.5f) };
                var m = new GameObject("Zeichen");
                m.transform.SetParent(go.transform, false);
                m.transform.localPosition = new Vector3(0f, 1.8f, 0f);
                f.Mark = m.AddComponent<SpriteRenderer>();
                f.Mark.enabled = false;
                go.transform.position = RoadSpot();
                crew.Add(f);
            }
            for (int i = crew.Count - 1; i >= 0; i--)
            {
                if (GameManager.Save.helpers.Contains(crew[i].State)) continue;
                Destroy(crew[i].Body.gameObject);
                crew.RemoveAt(i);
            }
        }

        /// <summary>Tipp auf einen Helfer: ein nettes Wort, und ist die Arbeitszeit um, öffnet sich das Helferbuch.</summary>
        public bool TapAt(Vector2 w)
        {
            foreach (Figure f in crew)
            {
                Vector2 d = w - (Vector2)f.Body.transform.position;
                if (Mathf.Abs(d.x) > 0.36f || d.y < -0.1f || d.y > 1.7f) continue;
                if (!HelperSystem.Works(f.State) && HelferUI.Instance != null) { HelferUI.Instance.OpenFor(f.Kind.id); return true; }
                f.Time = 4.6f;
                List<string> t = f.Kind.sayings;
                EventBus.RaiseToast(f.Kind.name + ": „" + t[Random.Range(0, t.Count)] + "“", "portrait_" + f.Kind.id + "_froehlich");
                return true;
            }
            return false;
        }

        public Vector2? PositionOf(string id)
        {
            Figure f = crew.Find(x => x.Kind.id == id);
            return f == null ? (Vector2?)null : (Vector2)f.Body.transform.position;
        }

        private void Drop(Figure f)
        {
            if (f.Job != null) taken.Remove(f.Job.Target.uid);
            f.Job = null;
            f.Work = 0f;
        }

        private void Update()
        {
            if (!GameManager.Ready) return;
            float dt = Time.deltaTime;
            tick -= dt;
            if (tick <= 0f)
            {
                tick = 1f;
                Sync();
                // Kam die App erst nach einer Weile zurück, wird die Zeit dazwischen nachgeholt.
                if (GameTime.Now - GameManager.Save.helperTick >= HelperSystem.OfflineSeconds + 30 && GameManager.Save.helperTick > 0) HelperSystem.CatchUp();
                else if (GameManager.Save.helpers.Count > 0) GameManager.Save.helperTick = GameTime.Now;
            }
            foreach (Figure f in crew) Step(f, dt);
        }

        private void Step(Figure f, float dt)
        {
            f.Time += dt;
            bool works = HelperSystem.Works(f.State);
            if (f.Paid && !works && !f.State.paused) EventBus.RaiseToast(f.Kind.name + " hat Feierabend. Mit neuem Lohn geht es gleich weiter.", "portrait_" + f.Kind.id + "_froehlich");
            f.Paid = works;
            string pose = "";
            Vector2 p = f.Body.transform.position;
            if (f.Work > 0f)
            {
                f.Work -= dt;
                pose = Pose(f.Job);
                if (f.Work <= 0f) Finish(f);
            }
            else if (f.Path.Count > 0)
            {
                Vector2 d = f.Path[0] - p;
                float step = (f.Job != null ? 1.9f : 0.9f) * dt;
                if (Mathf.Abs(d.x) > 0.02f) f.Right = d.x > 0f;
                if (d.magnitude <= step) { p = f.Path[0]; f.Path.RemoveAt(0); }
                else p += d.normalized * step;
                f.Body.transform.position = new Vector3(p.x, p.y, 0f);
                pose = "w" + Mathf.FloorToInt(f.Time * (f.Job != null ? 8f : 5f)) % 4;
            }
            else if (f.Job != null)
            {
                if (HelperSystem.StillFits(f.Job))
                {
                    f.Work = 1.7f;
                    f.Right = FarmGridManager.WorldOf(f.Job.Target).x > p.x;
                }
                else { Drop(f); f.Rest = 0.6f; }
            }
            else
            {
                f.Rest -= dt;
                if (f.Rest <= 0f) Next(f, p, works);
            }
            if (pose.Length == 0) pose = Mathf.Repeat(f.Time, 3.9f) < 0.15f ? "1" : Mathf.Repeat(f.Time, 9f) > 4.5f && Mathf.Repeat(f.Time, 9f) < 5.9f ? "2" : "0";
            f.Body.sprite = Art.Get("npc_" + f.Kind.id + "_" + pose);
            f.Body.flipX = f.Right;
            f.Body.sortingOrder = IsoGrid.SortOrder(p.y) + 4;
            f.Mark.enabled = HelperSystem.JustDone(f.State);
            if (!f.Mark.enabled) return;
            f.Mark.sprite = Art.Get("icon_taler");
            FarmObject.FitSprite(f.Mark, 0.42f);
            f.Mark.sortingOrder = 24000;
        }

        private static string Pose(HelperSystem.Job j)
        {
            if (j == null) return "0";
            string s = j.Skill == "saeen" || j.Skill == "giessen" ? j.Skill : j.Skill == "tiere" && AnimalStable.IsHungry(j.Target) ? "streicheln" : "ernten";
            return s + "_" + Mathf.FloorToInt(Time.time * 4f) % 2;
        }

        private void Next(Figure f, Vector2 p, bool works)
        {
            int zone = GameManager.Save.currentZone;
            if (works && !(BuildMode.Instance != null && BuildMode.Instance.Active))
            {
                HelperSystem.Job j = HelperSystem.Find(f.Kind, zone, taken, p);
                if (j != null)
                {
                    f.Job = j;
                    taken.Add(j.Target.uid);
                    HeikeController.Route(p, HeikeController.StandSpot(j.Target, p), f.Path);
                    return;
                }
                // Hier ist alles getan. Dann eben in einem anderen Gebiet weitermachen.
                j = HelperSystem.Find(f.Kind, 0, taken, null);
                if (j != null && j.Target.zone != zone) { HelperSystem.Do(f.State, j); f.Rest = 9f; return; }
            }
            f.Rest = Random.Range(3f, 8f);
            if (Random.value < 0.6f) HeikeController.Route(p, Stroll(), f.Path);
        }

        private void Finish(Figure f)
        {
            HelperSystem.Job j = f.Job;
            if (j != null && HelperSystem.Do(f.State, j) && ParticleEffectsManager.Instance != null)
            {
                Vector3 at = FarmGridManager.WorldOf(j.Target);
                if (j.Skill == "giessen") ParticleEffectsManager.Instance.Drops(at);
                else if (j.Skill == "saeen") ParticleEffectsManager.Instance.Burst("fx_staub", at, 4, 0.3f);
                else ParticleEffectsManager.Instance.Burst("fx_blatt_gruen", at, 5, 0.4f);
            }
            Drop(f);
            f.Rest = Random.Range(0.8f, 2.2f);
        }
    }
}
