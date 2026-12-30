using System;
using TMPro;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Kleines Fenster, in dem Heike ihren Geburtstag verrät. Das Datum bleibt nur auf dem eigenen Handy.</summary>
    public class BirthdayUI : UIWindow
    {
        public static BirthdayUI Instance { get; private set; }
        protected override string Title { get { return "Heikes Geburtstag"; } }
        protected override Vector2 Size { get { return new Vector2(1060, 720); } }

        private int day = 1, month = 1;
        private TextMeshProUGUI dayText, monthText;

        protected override void Awake() { Instance = this; }

        protected override void Build()
        {
            UIFactory.Image("Pünktchen", frame, "portrait_puenktchen_froehlich", -390, 170, 170, 180);
            UIFactory.Text(frame, "Verrätst du uns deinen Geburtstag? Dann feiert das ganze Tal mit dir.", 80, 176, 720, 130, 34);
            dayText = Row("Tag", 40, d => { day += d; });
            monthText = Row("Monat", -76, d => { month = (month + d + 11) % 12 + 1; });
            UIFactory.Button(frame, "ui_btn_wood", "Lieber nicht", -220, -240, 360, 100, () => { GameManager.Save.settings.birthDay = 0; Done("Alles klar. Gefeiert wird bei uns ja sowieso ständig!"); }, 32);
            UIFactory.Button(frame, "ui_btn_green", "Merken", 220, -240, 360, 100, () =>
            {
                GameManager.Save.settings.birthDay = day;
                GameManager.Save.settings.birthMonth = month;
                Done("Der " + CalendarSystem.DateText(day, month) + "! Pünktchen hat es sich an drei Stellen aufgeschrieben.");
            }, 36);
        }

        private TextMeshProUGUI Row(string name, float y, Action<int> step)
        {
            UIFactory.Text(frame, name, -340, y, 200, 60, 36, TextAlignmentOptions.Left, true);
            UIFactory.Button(frame, "ui_btn_gold", "–", -140, y, 110, 96, () => { step(-1); Refresh(); }, 50);
            UIFactory.Button(frame, "ui_btn_gold", "+", 380, y, 110, 96, () => { step(1); Refresh(); }, 50);
            return UIFactory.Text(frame, "", 120, y, 380, 80, 46, TextAlignmentOptions.Center, true);
        }

        public override void Open()
        {
            SettingsData s = GameManager.Save.settings;
            if (s.birthDay > 0 && s.birthMonth > 0) { day = s.birthDay; month = s.birthMonth; }
            else { day = GameTime.LocalNow.Day; month = GameTime.LocalNow.Month; }
            base.Open();
        }

        public override void Refresh()
        {
            // 2024 ist ein Schaltjahr, damit auch der 29. Februar wählbar ist
            int max = DateTime.DaysInMonth(2024, month);
            if (day < 1) day = max;
            else if (day > max) day = day == max + 1 ? 1 : max;
            dayText.text = day + ".";
            monthText.text = CalendarSystem.MonthName(month);
        }

        private void Done(string text)
        {
            GameManager.Save.birthdayAsked = true;
            GameManager.SaveSoon();
            Close();
            EventBus.RaiseToast(text, "deco_geburtstagstorte");
            if (SettingsUI.Instance != null && SettingsUI.Instance.IsOpen) SettingsUI.Instance.Refresh();
        }
    }
}
