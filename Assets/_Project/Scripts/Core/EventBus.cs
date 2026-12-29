using System;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Lose Kopplung aller Systeme: Wer etwas erlebt, erzählt es hier; wer es wissen will, hört zu.</summary>
    public static class EventBus
    {
        public static event Action WalletChanged;
        public static event Action InventoryChanged;
        public static event Action FarmChanged;
        public static event Action QuestsChanged;
        public static event Action SettingsChanged;
        public static event Action OrdersChanged;
        public static event Action<int> ZoneChanged;
        public static event Action<int> LevelUp;
        public static event Action<string, string, int> Progress;
        public static event Action<string, string> Toast;
        public static event Action<PlacedObject> ObjectChanged;
        public static event Action<string, int, Vector3> Gained;

        /// <summary>Während die Helfer eine lange Abwesenheit nachholen, bleibt die Anzeige still. Zähler und Aufgaben laufen weiter.</summary>
        public static bool Quiet;

        public static void RaiseWallet() { if (!Quiet && WalletChanged != null) WalletChanged(); }
        public static void RaiseInventory() { if (!Quiet && InventoryChanged != null) InventoryChanged(); }
        public static void RaiseFarm() { if (FarmChanged != null) FarmChanged(); }
        public static void RaiseQuests() { if (!Quiet && QuestsChanged != null) QuestsChanged(); }
        public static void RaiseSettings() { if (SettingsChanged != null) SettingsChanged(); }
        public static void RaiseOrders() { if (OrdersChanged != null) OrdersChanged(); }
        public static void RaiseZone(int zone) { if (ZoneChanged != null) ZoneChanged(zone); }
        public static void RaiseLevelUp(int level) { if (LevelUp != null) LevelUp(level); }
        public static void RaiseProgress(string type, string target, int amount) { if (Progress != null) Progress(type, target, amount); }
        public static void RaiseToast(string text, string sprite = "") { if (!Quiet && Toast != null) Toast(text, sprite); }
        public static void RaiseObject(PlacedObject o) { if (!Quiet && ObjectChanged != null) ObjectChanged(o); }

        /// <summary>Etwas wurde an einer Stelle in der Welt gewonnen (für fliegende Symbole). Kennungen: Item-Id, "taler", "stars", "ep".</summary>
        public static void RaiseGained(string id, int amount, Vector3 world) { if (!Quiet && Gained != null) Gained(id, amount, world); }
    }
}
