using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Lässt Hund und Katze über den Hof laufen: Sie folgen Heike, schnuppern, dösen und schlafen gern in ihrem Häuschen.</summary>
    public class PetController : MonoBehaviour
    {
        private class Figure
        {
            public PetState State;
            public SpriteRenderer Body;
            public readonly List<Vector2> Path = new List<Vector2>();
            public float Time, Rest, Calm;
            public bool Right, Sleeping, Sniffing;
        }

        public static PetController Instance { get; private set; }
        private readonly List<Figure> pets = new List<Figure>();
        private float tick;

        private void Awake() { Instance = this; }
        private void OnDestroy() { if (Instance == this) Instance = null; }
        private void OnEnable() { EventBus.ZoneChanged += OnZone; }
        private void OnDisable() { EventBus.ZoneChanged -= OnZone; }

        private void OnZone(int zone)
        {
            foreach (Figure f in pets) Destroy(f.Body.gameObject);
            pets.Clear();
            tick = 0f;
        }

        private static Vector2 Heike { get { return HeikeController.Instance != null ? (Vector2)HeikeController.Instance.transform.position : Vector2.zero; } }

        private static Vector2 Beside(Vector2 p) { return p + new Vector2(Random.Range(0.55f, 1.15f) * (Random.value < 0.5f ? -1f : 1f), Random.Range(-0.4f, 0.3f)); }

        private static PlacedObject House(string id)
        {
            string deco = "deko_" + GameDatabase.Pet(id).house;
            return GameManager.Save.objects.Find(o => o.id == deco && o.zone == GameManager.Save.currentZone);
        }

        private void Sync()
        {
            foreach (PetState s in GameManager.Save.pets)
            {
                // Wer zu Hause bleibt, ist nur auf der Hauptwiese zu sehen.
                bool here = !s.home || GameManager.Save.currentZone == 1;
                Figure f = pets.Find(x => x.State == s);
                if (f != null && !here) { Destroy(f.Body.gameObject); pets.Remove(f); }
                if (f != null || !here) continue;
                var go = new GameObject("ani_" + s.id);
                go.transform.SetParent(transform, false);
                PlacedObject house = House(s.id);
                Vector2 p = Beside(s.home && house != null ? (Vector2)FarmGridManager.WorldOf(house) : Heike);
                go.transform.position = new Vector3(p.x, p.y, 0f);
                pets.Add(new Figure { State = s, Body = go.AddComponent<SpriteRenderer>(), Time = Random.value * 9f, Rest = 1f });
            }
        }

        public bool TapAt(Vector2 w)
        {
            foreach (Figure f in pets)
            {
                Vector2 d = w - (Vector2)f.Body.transform.position;
                if (Mathf.Abs(d.x) > 0.42f || d.y < -0.15f || d.y > 0.75f) continue;
                f.Sleeping = f.Sniffing = false;
                f.Path.Clear();
                f.Time = 3.5f;
                f.Rest = 4f;
                f.Calm = 0f;
                PetSystem.Pet(f.State.id, f.Body.transform.position);
                return true;
            }
            return false;
        }

        private void Update()
        {
            if (!GameManager.Ready) return;
            float dt = Time.deltaTime;
            tick -= dt;
            if (tick <= 0f) { tick = 1f; Sync(); }
            foreach (Figure f in pets) Step(f, dt);
        }

        private void Step(Figure f, float dt)
        {
            f.Time += dt;
            Vector2 p = f.Body.transform.position;
            Vector2 h = Heike;
            float away = (h - p).magnitude;
            int frame;
            if (f.Path.Count > 0)
            {
                Vector2 d = f.Path[0] - p;
                float step = (away > 3f && !f.State.home ? 3.1f : 1.5f) * dt;
                if (Mathf.Abs(d.x) > 0.02f) f.Right = d.x > 0f;
                if (d.magnitude <= step) { p = f.Path[0]; f.Path.RemoveAt(0); }
                else p += d.normalized * step;
                f.Body.transform.position = new Vector3(p.x, p.y, 0f);
                frame = Mathf.Repeat(f.Time, 0.3f) < 0.15f ? 3 : 4;
            }
            else
            {
                f.Rest -= dt;
                f.Calm += dt;
                bool follow = !f.State.home && away > 2.1f;
                if (follow) { f.Sleeping = f.Sniffing = false; f.Calm = 0f; HeikeController.Route(p, Beside(h), f.Path); }
                else if (f.Rest <= 0f && !f.Sleeping) Decide(f, p, h);
                frame = f.Sleeping ? 5 : f.Sniffing ? (Mathf.Repeat(f.Time, 1.1f) < 0.8f ? 2 : 0) : Mathf.Repeat(f.Time, 3.6f) < 0.16f || Mathf.Repeat(f.Time, 11f) > 9.6f ? 1 : 0;
            }
            f.Body.sprite = Art.Get("ani_" + f.State.id + "_" + frame);
            f.Body.flipX = f.Right;
            f.Body.sortingOrder = IsoGrid.SortOrder(p.y) + 5;
        }

        private static void Decide(Figure f, Vector2 p, Vector2 h)
        {
            f.Sniffing = false;
            f.Rest = Random.Range(3f, 7f);
            float r = Random.value;
            if (f.Calm > 14f && r < 0.5f)
            {
                PlacedObject house = House(f.State.id);
                Vector2 bed = house != null ? (Vector2)FarmGridManager.WorldOf(house) + new Vector2(0f, -0.42f) : p;
                if (house != null && (bed - p).magnitude > 0.3f && (bed - h).magnitude < 5f || f.State.home && house != null && (bed - p).magnitude > 0.3f) { HeikeController.Route(p, bed, f.Path); return; }
                f.Sleeping = true;
            }
            else if (r < 0.75f) f.Sniffing = true;
            else HeikeController.Route(p, Beside(f.State.home ? p : h), f.Path);
        }
    }
}
