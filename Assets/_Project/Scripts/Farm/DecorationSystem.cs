using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Hof-Charme: Je hübscher der Hof, desto öfter kommen kleine Überraschungen und Extra-Erfahrung.</summary>
    public static class DecorationSystem
    {
        public static int Charm
        {
            get
            {
                int c = 0;
                foreach (PlacedObject o in GameManager.Save.objects)
                {
                    BuildDef d = BuildCatalog.Get(o.id);
                    if (d != null && d.Charm > 0) c += o.zone == 4 ? d.Charm * 2 : d.Charm;
                    else if (o.id == "haus") c += (o.level - 1) * 20;
                }
                return c;
            }
        }

        public static int EpPerHour { get { return Mathf.RoundToInt(Charm * 0.35f * (1f + GameManager.Save.level * 0.05f)); } }

        /// <summary>Alle 10 Minuten Extra-Erfahrung (auch rückwirkend, höchstens 12 Stunden).</summary>
        public static void Tick()
        {
            SaveData s = GameManager.Save;
            long now = GameTime.Now;
            if (s.nextPassiveEp == 0) { s.nextPassiveEp = now + 600; return; }
            if (now < s.nextPassiveEp) return;
            long parts = System.Math.Min(72, 1 + (now - s.nextPassiveEp) / 600);
            s.nextPassiveEp = now + 600;
            int ep = Mathf.RoundToInt(EpPerHour / 6f * parts);
            if (ep > 0) LevelSystem.AddEp(ep);
        }

        public static bool GiftReady { get { return Charm >= 20 && GameTime.Now >= GameManager.Save.nextCharmGift; } }

        /// <summary>Pünktchen bringt eine Überraschung vorbei.</summary>
        public static void TakeGift(Vector3 at)
        {
            if (!GiftReady) return;
            SaveData s = GameManager.Save;
            int c = Charm;
            s.nextCharmGift = GameTime.Now + System.Math.Max(3600, 14400 - c * 12);
            int taler = 15 * s.level + c / 2;
            GameManager.Earn(taler);
            EventBus.RaiseGained("taler", taler, at);
            string item = Random.value < 0.35f ? "feenduenger" : Random.value < 0.4f ? "zaubergiesskanne" : "hofmist";
            int n = item == "hofmist" ? 4 : 1;
            InventoryManager.Add(item, n);
            EventBus.RaiseGained(item, n, at + new Vector3(0.4f, 0.2f, 0f));
            EventBus.RaiseToast("Pünktchen hat dir etwas mitgebracht: " + n + "x " + GameDatabase.ItemName(item, n) + "!", "portrait_puenktchen_froehlich");
            GameManager.SaveSoon();
        }
    }
}
