using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Hund und Katze: wie sie auf den Hof kommen, was sie mögen und was sie finden.</summary>
    public static class PetSystem
    {
        public static PetState State(string id) { return GameManager.Save.pets.Find(p => p.id == id); }

        public static string Name(string id)
        {
            PetState s = State(id);
            return s != null && !string.IsNullOrEmpty(s.name) ? s.name : GameDatabase.Pet(id).name;
        }

        /// <summary>Lässt neue Hausgenossen einziehen, sobald das Level reicht. Läuft nur, wenn gerade nichts anderes erzählt wird.</summary>
        public static bool Tick()
        {
            foreach (PetData p in GameDatabase.Pets.pets)
            {
                if (p.level > GameManager.Save.level || State(p.id) != null) continue;
                PetData d = p;
                DialogueSystem.Play(d.title, d.lines, () =>
                {
                    if (State(d.id) != null) return;
                    GameManager.Save.pets.Add(new PetState { id = d.id, name = d.name });
                    LevelSystem.AddEp(10 + d.level * 4);
                    EventBus.RaiseToast(d.name + " wohnt jetzt bei dir!", "ani_" + d.id + "_1");
                    GameManager.SaveSoon();
                });
                return true;
            }
            return false;
        }

        /// <summary>Streicheln geht immer. Einmal am Tag gibt es dafür ein Fundstück.</summary>
        public static void Pet(string id, Vector3 at)
        {
            PetState s = State(id);
            PetData d = GameDatabase.Pet(id);
            if (s == null) return;
            AudioManager.PlayAnimal(id);
            Haptics.Light();
            if (ParticleEffectsManager.Instance != null) ParticleEffectsManager.Instance.Hearts(at + new Vector3(0f, 0.5f, 0f));
            string name = Name(id);
            if (s.lastFind != GameTime.Today)
            {
                s.lastFind = GameTime.Today;
                string item = Random.value < 0.3f ? "feenduenger" : Random.value < 0.5f ? "hofmist" : FishingSystem.Unlocked ? "fischbrot" : "hofmist";
                int n = item == "feenduenger" ? 1 : 3;
                int taler = 10 + GameManager.Save.level * 6;
                InventoryManager.Add(item, n);
                GameManager.Earn(taler);
                EventBus.RaiseGained(item, n, at);
                EventBus.RaiseGained("taler", taler, at + new Vector3(0.4f, 0.2f, 0f));
                EventBus.RaiseToast(string.Format(d.find, name) + " " + n + "x " + GameDatabase.ItemName(item, n), "item_" + item);
            }
            if (GameTime.Now - s.lastPet < 45) return;
            s.lastPet = GameTime.Now;
            s.cuddles++;
            GameManager.Count("pet", 1);
            EventBus.RaiseProgress("pet", id, 1);
            LevelSystem.AddEp(2, at);
            if (s.cuddles % 3 == 1) EventBus.RaiseToast(string.Format(d.texts[Random.Range(0, d.texts.Count)], name), "ani_" + id + "_1");
            GameManager.SaveSoon();
        }
    }
}
