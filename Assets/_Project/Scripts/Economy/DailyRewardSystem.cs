namespace HeikesMaerchenhof
{
    /// <summary>Sieben kleine Geschenke im Kreis. Wer pausiert, macht einfach beim nächsten weiter.</summary>
    public static class DailyRewardSystem
    {
        public class Gift { public string Item; public int Amount; }

        public static bool Available { get { return GameManager.Save.lastGiftDay != GameTime.Today; } }
        public static int Index { get { return GameManager.Save.giftIndex % 7; } }

        public static Gift[] Gifts
        {
            get
            {
                int lv = GameManager.Save.level;
                return new[]
                {
                    new Gift { Item = "taler", Amount = 40 + 20 * lv },
                    new Gift { Item = "hofmist", Amount = 5 },
                    new Gift { Item = "stars", Amount = 1 },
                    new Gift { Item = "feenduenger", Amount = 2 },
                    new Gift { Item = "taler", Amount = 80 + 40 * lv },
                    new Gift { Item = "zaubergiesskanne", Amount = 2 },
                    new Gift { Item = "stars", Amount = 3 }
                };
            }
        }

        public static Gift Claim()
        {
            if (!Available) return null;
            Gift g = Gifts[Index];
            GameManager.Save.lastGiftDay = GameTime.Today;
            GameManager.Save.giftIndex++;
            Give(g.Item, g.Amount);
            GameManager.SaveSoon();
            return g;
        }

        public static void Give(string item, int amount)
        {
            if (item == "taler") GameManager.Earn(amount);
            else if (item == "stars") GameManager.Earn(0, amount);
            else if (item == "ep") LevelSystem.AddEp(amount);
            else InventoryManager.Add(item, amount);
        }
    }
}
