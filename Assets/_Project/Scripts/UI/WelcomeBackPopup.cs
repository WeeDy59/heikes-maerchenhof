using System.Collections.Generic;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>„Während du weg warst...“ – zeigt, was inzwischen gewachsen und fertig geworden ist.</summary>
    public class WelcomeBackPopup : UIWindow
    {
        public static WelcomeBackPopup Instance { get; private set; }
        private const int MinAbsence = 300;
        private long away;
        private int ep;
        private HelperSystem.Report work;
        private RectTransform body;
        protected override string Title { get { return "Während du weg warst..."; } }
        protected override Vector2 Size { get { return new Vector2(1180, 800); } }

        protected override void Awake() { Instance = this; }
        protected override void Build() { body = UIFactory.Rect("Inhalt", frame, 0, 0, 10, 10); }

        public void CheckReturn()
        {
            if (!GameManager.Ready || !GameManager.Save.letterRead || IsOpen) return;
            away = GameTime.Now - GameManager.LastVisit;
            GameManager.MarkVisitHandled();
            work = HelperSystem.CatchUp();
            if (away < MinAbsence)
            {
                if (work != null) EventBus.RaiseToast("Deine Helfer waren fleißig: " + work.Jobs + "x mit angepackt.", "item_helfer");
                return;
            }
            ep = Mathf.RoundToInt(DecorationSystem.EpPerHour * Mathf.Min(away, 12 * 3600) / 3600f);
            GameManager.Save.nextPassiveEp = GameTime.Now + 600;
            CropSystem.RefillTank();
            Open();
        }

        public override void Refresh()
        {
            SaveData s = GameManager.Save;
            int ripe = 0, trees = 0, animals = 0, goods = 0;
            foreach (PlacedObject o in s.objects)
            {
                if (CropSystem.IsRipe(o)) ripe++;
                else if (o.id.StartsWith("baum_") && TreeSystem.IsRipe(o)) trees++;
                else if (o.id.StartsWith("stall_") && AnimalStable.IsReady(o)) animals++;
                else if (o.jobs.Count > 0) goods += WorkshopSystem.ReadyCount(o);
            }
            UIFactory.Clear(body);
            UIFactory.Image("Pünktchen", body, "portrait_puenktchen_froehlich", -410, 40, 300, 340);
            UIFactory.Text(body, "Schön, dass du wieder da bist!\n" + GameTime.Format(away - away % 60) + " ist es her.", 160, 236, 720, 100, 32);
            var rows = new List<KeyValuePair<string, string>>();
            if (ripe > 0) rows.Add(new KeyValuePair<string, string>("icon_ernte", ripe == 1 ? "Ein Beet ist reif" : ripe + " Beete sind reif"));
            if (trees > 0) rows.Add(new KeyValuePair<string, string>("item_apfel", trees == 1 ? "Ein Baum trägt Früchte" : trees + " Bäume tragen Früchte"));
            if (animals > 0) rows.Add(new KeyValuePair<string, string>("item_ei", animals == 1 ? "Ein Stall hat etwas für dich" : animals + " Ställe haben etwas für dich"));
            if (goods > 0) rows.Add(new KeyValuePair<string, string>("item_bauernbrot", goods == 1 ? "Eine Leckerei ist fertig" : goods + " Aufträge sind fertig"));
            if (ep > 0) rows.Add(new KeyValuePair<string, string>("icon_charme", "Dein Hof-Charme brachte " + UIFactory.Number(ep) + " EP"));
            rows.Add(new KeyValuePair<string, string>("icon_wasser", "Deine Gießkanne ist aufgefüllt"));
            if (work != null) Helpers(rows);
            for (int i = 0; i < rows.Count && i < 6; i++)
            {
                float y = 136 - i * 64;
                UIFactory.Image("Bild", body, rows[i].Key, -120, y, 56, 56);
                UIFactory.Text(body, rows[i].Value, 210, y, 560, 50, 29, TextAlignmentOptions.Left);
            }
            UIFactory.Button(body, "ui_btn_green", "Auf den Hof!", 0, -290, 400, 96, Close, 38);
        }

        /// <summary>Die Arbeit der Helfer steht ganz oben: wer da war, was geschafft und was geerntet wurde.</summary>
        private void Helpers(List<KeyValuePair<string, string>> rows)
        {
            string who = work.Who.Count > 2 ? "Deine Helfer" : string.Join(" und ", work.Who.ConvertAll(GameDatabase.SpeakerName));
            rows.Insert(0, new KeyValuePair<string, string>(work.Who.Count > 2 ? "item_helfer" : "portrait_" + work.Who[0] + "_stolz", who + ": " + work.Jobs + "x angepackt"));
            if (work.Items.Count == 0) return;
            string got = "";
            for (int i = 0; i < work.Items.Count && i < 2; i++) got += (i > 0 ? ", " : "") + work.Items[i].count + "x " + GameDatabase.ItemName(work.Items[i].id, work.Items[i].count);
            rows.Insert(1, new KeyValuePair<string, string>("item_" + work.Items[0].id, "Geerntet: " + got + (work.Items.Count > 2 ? " und mehr" : "")));
        }

        protected override void OnClosed()
        {
            if (ep > 0) LevelSystem.AddEp(ep);
            ep = 0;
            if (DailyRewardSystem.Available && GiftUI.Instance != null) GiftUI.Instance.Open();
        }
    }
}
