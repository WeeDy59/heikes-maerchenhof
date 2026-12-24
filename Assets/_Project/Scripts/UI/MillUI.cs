namespace HeikesMaerchenhof
{
    /// <summary>Fenster der Windmühle: gleiche Bedienung wie jede Werkstube, nur mit Mehl in der Luft.</summary>
    public class MillUI : WorkshopUI
    {
        public static new MillUI Instance { get; private set; }
        protected override string Title { get { return "Windmühle"; } }
        protected override void Awake() { Instance = this; }
    }
}
