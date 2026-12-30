using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Dorfbewohner und Kundschaft: spazieren auf dem Dorfweg, winken und warten geduldig mit ihren Wünschen.</summary>
    public class VillagerController : MonoBehaviour
    {
        private class Person
        {
            public string Key, Friend = "";
            public int Order;
            public SpriteRenderer Body, Mark;
            public Vector2 Pos, Target;
            public float Time, Wait;
            public bool Leaving;
        }

        public static VillagerController Instance { get; private set; }
        private readonly List<Person> people = new List<Person>();
        private float tick;

        // Wer sich in welchem Gebiet am wohlsten fühlt
        private static readonly string[][] Home =
        {
            new[] { "fridolin", "berta", "clara", "pauline" }, new[] { "jonas", "berta" }, new[] { "flora" }, new[] { "clara", "rosalie", "jonas" },
            new[] { "hinnerk", "lotte" }, new[] { "aurelius", "lotte" },
            new[] { "fridolin", "berta" }, new[] { "flora", "lotte" }, new[] { "rosalie", "aurelius" }, new[] { "jonas", "clara", "mathilde" },
            new[] { "enno", "fiete", "hinnerk" }, new[] { "linnea", "flora", "clara" }
        };

        private void Awake() { Instance = this; }
        private void OnDestroy() { if (Instance == this) Instance = null; }
        private void OnEnable() { EventBus.ZoneChanged += OnZone; }
        private void OnDisable() { EventBus.ZoneChanged -= OnZone; }

        private void OnZone(int zone)
        {
            foreach (Person p in people) Destroy(p.Body.gameObject);
            people.Clear();
            tick = 0f;
        }

        private static float PathY(float x)
        {
            int z = GameManager.Save.currentZone;
            return (z == 5 || z == 11 ? 4.2f : 4.85f) + 0.12f * Mathf.Sin(x * 0.6f + z);
        }

        private Person Add(string key, float x)
        {
            var go = new GameObject(key);
            go.transform.SetParent(transform, false);
            var p = new Person { Key = key, Body = go.AddComponent<SpriteRenderer>(), Pos = new Vector2(x, PathY(x)), Time = Random.value * 9f };
            var m = new GameObject("Zeichen");
            m.transform.SetParent(go.transform, false);
            m.transform.localPosition = new Vector3(0f, 1.75f, 0f);
            p.Mark = m.AddComponent<SpriteRenderer>();
            p.Mark.enabled = false;
            p.Target = p.Pos;
            people.Add(p);
            return p;
        }

        private void Sync()
        {
            SaveData s = GameManager.Save;
            int z = s.currentZone;
            foreach (string id in Home[z - 1])
            {
                if (!FriendshipSystem.IsKnown(id) || people.Exists(p => p.Friend == id)) continue;
                Person n = Add("npc_" + id, Random.Range(-10f, 1f));
                n.Friend = id;
            }
            if (z != 1) return;
            for (int i = 0; i < s.orders.Count; i++)
            {
                OrderState o = s.orders[i];
                Person p = people.Find(x => x.Order == o.uid);
                if (p == null) { p = Add(o.look, 13.5f); p.Order = o.uid; }
                float x0 = 5.2f + i * 1.15f;
                p.Target = new Vector2(x0, PathY(x0));
            }
            foreach (Person p in people)
            {
                if (p.Order == 0 || p.Leaving || s.orders.Exists(o => o.uid == p.Order)) continue;
                p.Leaving = true;
                p.Target = new Vector2(14f, PathY(14f));
            }
        }

        /// <summary>Tipp auf eine Person: Kundschaft öffnet die Bestellungen, Freunde ihr Freundschaftsbuch.</summary>
        public bool TapAt(Vector2 w)
        {
            foreach (Person p in people)
            {
                Vector2 d = w - p.Pos;
                if (Mathf.Abs(d.x) > 0.4f || d.y < -0.1f || d.y > 1.9f) continue;
                if (p.Order != 0 && OrdersUI.Instance != null) { OrdersUI.Instance.Open(); return true; }
                if (p.Friend.Length > 0 && FriendsUI.Instance != null) { FriendsUI.Instance.OpenFor(p.Friend); return true; }
            }
            return false;
        }

        private void Update()
        {
            if (!GameManager.Ready) return;
            float dt = Time.deltaTime;
            tick -= dt;
            if (tick <= 0f) { tick = 1f; Sync(); }
            for (int i = people.Count - 1; i >= 0; i--)
            {
                Person p = people[i];
                p.Time += dt;
                Vector2 d = p.Target - p.Pos;
                bool walking = d.magnitude > 0.04f;
                if (walking)
                {
                    p.Pos += d.normalized * Mathf.Min(d.magnitude, (p.Order != 0 ? 1.5f : 0.6f) * dt);
                    p.Body.flipX = d.x > 0f;
                }
                else if (p.Leaving)
                {
                    Destroy(p.Body.gameObject);
                    people.RemoveAt(i);
                    continue;
                }
                else if (p.Friend.Length > 0)
                {
                    p.Wait -= dt;
                    if (p.Wait <= 0f)
                    {
                        p.Wait = Random.Range(6f, 15f);
                        float x = Mathf.Clamp(p.Pos.x + Random.Range(-3f, 3f), -10.5f, 2.6f);
                        p.Target = new Vector2(x, PathY(x));
                    }
                }
                int frame = Mathf.Repeat(p.Time, 3.9f) < 0.15f ? 1 : !walking && Mathf.Repeat(p.Time, 7f) < 1.1f ? 2 : 0;
                p.Body.sprite = Art.Get(p.Key + "_" + frame);
                float hop = walking ? Mathf.Abs(Mathf.Sin(p.Time * 9f)) * 0.045f : 0f;
                p.Body.transform.position = new Vector3(p.Pos.x, p.Pos.y + hop, 0f);
                p.Body.transform.rotation = Quaternion.Euler(0f, 0f, walking ? Mathf.Sin(p.Time * 9f) * 2.2f : 0f);
                p.Body.sortingOrder = IsoGrid.SortOrder(p.Pos.y) + 4;
                bool talk = p.Friend.Length > 0 && FriendshipSystem.EpisodeReady(p.Friend);
                bool order = p.Order != 0 && !p.Leaving && !walking;
                p.Mark.enabled = talk || order;
                if (!p.Mark.enabled) continue;
                p.Mark.sprite = Art.Get(talk ? "icon_herz" : "icon_quest");
                FarmObject.FitSprite(p.Mark, 0.42f);
                p.Mark.sortingOrder = 24000;
            }
        }
    }
}
