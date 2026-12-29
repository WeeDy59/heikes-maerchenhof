using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Kundschaft am Verkaufsstand: liebevolle Wünsche, gute Bezahlung und niemals Zeitdruck.</summary>
    public static class CustomerOrderSystem
    {
        public const int MaxOrders = 4;

        public static bool Open { get { return GameManager.Save.objects.Exists(o => o.id == "stand"); } }

        public static void Tick()
        {
            SaveData s = GameManager.Save;
            if (!Open || s.orders.Count >= MaxOrders || GameTime.Now < s.nextOrder) return;
            OrderState o = Create();
            if (o == null) return;
            s.orders.Add(o);
            s.nextOrder = GameTime.Now + (s.orders.Count < 2 ? 40 : 200);
            EventBus.RaiseOrders();
        }

        public static OrderState Create()
        {
            SaveData s = GameManager.Save;
            var pool = GameDatabase.Items.items.FindAll(i => i.category != "besonderes" && i.category != "futter" && i.level >= s.level / 5 && QuestManager.Producible(i.id));
            if (pool.Count == 0) return null;
            var o = new OrderState { uid = s.nextUid++ };
            int kinds = Mathf.Min(pool.Count, 1 + Random.Range(0, s.level < 4 ? 1 : s.level < 12 ? 2 : 3));
            float worth = 0f;
            for (int i = 0; i < kinds; i++)
            {
                ItemData d = pool[Random.Range(0, pool.Count)];
                pool.Remove(d);
                int n = d.category == "feld" ? Random.Range(3, 7 + Mathf.Min(8, s.level / 4)) : d.category == "leckerei" || d.category == "fisch" ? Random.Range(1, 3) : Random.Range(2, 5);
                o.wishes.Add(new ItemStack { id = d.id, count = n });
                worth += d.price * n;
            }
            CustomerTexts t = GameDatabase.Customers;
            o.greeting = t.greetings[Random.Range(0, t.greetings.Count)];
            var known = GameDatabase.Friends.friends.FindAll(f => FriendshipSystem.IsKnown(f.id));
            if (known.Count > 0 && Random.value < 0.3f)
            {
                o.friend = known[Random.Range(0, known.Count)].id;
                o.customer = GameDatabase.SpeakerName(o.friend);
                o.look = "npc_" + o.friend;
            }
            else
            {
                o.customer = t.names[Random.Range(0, t.names.Count)];
                bool man = o.customer.StartsWith("Herr ") || o.customer.StartsWith("Der ") || o.customer.StartsWith("Onkel ");
                o.look = man ? "npc_gast2" : StorybookSpriteGenerator.StableHash(o.customer) % 2 == 0 ? "npc_gast1" : "npc_gast3";
            }
            o.taler = Mathf.RoundToInt(worth * 1.75f + 10 + s.level * 3);
            o.ep = Mathf.Max(6, Mathf.RoundToInt(LevelSystem.Needed(s.level) * 0.035f + worth * 0.05f));
            return o;
        }

        public static bool CanServe(OrderState o)
        {
            foreach (ItemStack w in o.wishes) if (InventoryManager.Count(w.id) < w.count) return false;
            return true;
        }

        /// <summary>Gibt den Dank des Kunden zurück oder null, wenn noch etwas fehlt.</summary>
        public static string Serve(OrderState o)
        {
            if (!CanServe(o) || !GameManager.Save.orders.Remove(o)) return null;
            foreach (ItemStack w in o.wishes) InventoryManager.Remove(w.id, w.count);
            GameManager.Earn(o.taler);
            LevelSystem.AddEp(o.ep);
            GameManager.Count("order", 1);
            if (!string.IsNullOrEmpty(o.friend)) FriendshipSystem.AddHeart(o.friend);
            EventBus.RaiseProgress("order", "", 1);
            GameManager.Save.nextOrder = System.Math.Min(GameManager.Save.nextOrder, GameTime.Now + 45);
            EventBus.RaiseOrders();
            GameManager.SaveSoon();
            List<string> t = GameDatabase.Customers.thanks;
            return t[Random.Range(0, t.Count)];
        }

        public static string Decline(OrderState o)
        {
            GameManager.Save.orders.Remove(o);
            GameManager.Save.nextOrder = GameTime.Now + 60;
            EventBus.RaiseOrders();
            List<string> t = GameDatabase.Customers.goodbyes;
            return t[Random.Range(0, t.Count)];
        }
    }
}
