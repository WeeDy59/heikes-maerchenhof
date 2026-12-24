using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Hält die Oberfläche aus Kameralöchern und runden Ecken heraus.</summary>
    public class SafeAreaHandler : MonoBehaviour
    {
        private Rect last;
        private Vector2 lastScreen;

        private void OnEnable() { Apply(); }
        private void Update() { if (Screen.safeArea != last || lastScreen.x != Screen.width || lastScreen.y != Screen.height) Apply(); }

        private void Apply()
        {
            last = Screen.safeArea;
            lastScreen = new Vector2(Screen.width, Screen.height);
            if (lastScreen.x < 1f || lastScreen.y < 1f) return;
            var r = (RectTransform)transform;
            r.anchorMin = new Vector2(last.xMin / lastScreen.x, last.yMin / lastScreen.y);
            r.anchorMax = new Vector2(last.xMax / lastScreen.x, last.yMax / lastScreen.y);
            r.offsetMin = r.offsetMax = Vector2.zero;
        }
    }
}
