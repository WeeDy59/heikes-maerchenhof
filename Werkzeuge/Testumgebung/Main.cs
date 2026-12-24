using System; using System.Collections.Generic; using System.Linq; using UnityEngine; using UnityEngine.UI; using HeikesMaerchenhof; using Sim;
public static class Prog{
 public const string OUT="/tmp/claude-0/s/238908589760/scratchpad/sim/shots/";
 static T W<T>(string n)where T:Component{return new GameObject(n).AddComponent<T>();}
 static void Win(Type t,Transform c){var g=new GameObject(t.Name,typeof(RectTransform));g.transform.SetParent(c,false);var r=(RectTransform)g.transform;r.anchorMin=Vector2.zero;r.anchorMax=Vector2.one;r.offsetMin=r.offsetMax=Vector2.zero;g.AddComponent(t);}
 static Transform Ui(bool safe){var c=new GameObject("Oberfläche",typeof(RectTransform));c.AddComponent<Canvas>();((RectTransform)c.transform).rootSize=new Vector2(Screen.width/Engine.uiScale,Screen.height/Engine.uiScale);W<UnityEngine.EventSystems.EventSystem>("EventSystem");if(!safe)return c.transform;var a=new GameObject("Sicher",typeof(RectTransform));a.transform.SetParent(c.transform,false);var r=(RectTransform)a.transform;r.anchorMin=Vector2.zero;r.anchorMax=Vector2.one;r.offsetMin=r.offsetMax=Vector2.zero;return a.transform;}
 static void Core(){W<AudioManager>("Audio");W<GameManager>("GM");W<TimeManager>("Zeit");W<GitHubUpdateChecker>("GH");}
 public static void Load(string s){
  if(s=="MainMenu"){Core();var c=new GameObject("Kamera");c.AddComponent<Camera>().orthographic=true;var u=Ui(false);foreach(var t in new[]{typeof(MainMenuUI),typeof(SettingsUI),typeof(DedicationLetterUI),typeof(ConfirmPopup),typeof(UpdatePopupUI),typeof(FloatingFeedbackUI)})Win(t,u);return;}
  Core();var k=new GameObject("Kamera");k.AddComponent<Camera>();k.transform.position=new Vector3(0,0,-10);k.AddComponent<FarmCameraController>();
  W<ZoneManager>("Gebiete");W<FarmGridManager>("Hof");W<VillagerController>("Dorf");W<BuildMode>("Bau");W<ParticleEffectsManager>("FX");W<DayNightWeatherController>("Tag");W<AmbientLifeController>("Leben");W<FarmInteractionController>("Steuerung");W<StoryManager>("Story");W<RemoteContentLoader>("Remote");W<FarmSceneController>("Ablauf");
  var ui=Ui(true);foreach(var t in new[]{typeof(HUDController),typeof(TutorialOverlay),typeof(RadialActionMenu),typeof(BuildModeUI),typeof(FloatingFeedbackUI),typeof(ShopUI),typeof(BarnUI),typeof(MillUI),typeof(WorkshopUI),typeof(ObjectInfoUI),typeof(SeedPickerUI),typeof(OrdersUI),typeof(QuestBookUI),typeof(FriendsUI),typeof(ZoneMapUI),typeof(GiftUI),typeof(ProfileUI),typeof(SettingsUI),typeof(DialogueUI),typeof(RewardPopup),typeof(LevelUpPopup),typeof(WelcomeBackPopup),typeof(LetterUI),typeof(DedicationLetterUI),typeof(ConfirmPopup),typeof(UpdatePopupUI)})Win(t,ui);}
 public static void F(int n){for(int i=0;i<n;i++)Engine.Frame(1/30f);}
 static int shot;public static bool Big; public static void Shot(string n){System.IO.Directory.CreateDirectory(OUT);Draw.Shot(OUT+n+".png");shot++;}
 public static void Size(int w,int h){Screen.width=w;Screen.height=h;Engine.uiScale=Math.Min(w/1920f,h/1080f);}
 // echter Fingertipp: erst Oberfläche, sonst Spielwelt
 public static void Tap(Vector2 p){var b=Draw.ButtonAt(p);if(b!=null){if(b.interactable){foreach(var h in b.gameObject.comps.OfType<UnityEngine.EventSystems.IPointerDownHandler>())h.OnPointerDown(null);F(1);foreach(var h in b.gameObject.comps.OfType<UnityEngine.EventSystems.IPointerUpHandler>())h.OnPointerUp(null);b.onClick.Invoke();}F(1);return;}Touches(p);F(1);}
 static void T(UnityEngine.InputSystem.TouchPhase ph,Vector2 p){UnityEngine.InputSystem.EnhancedTouch.Touch.activeTouches.Clear();UnityEngine.InputSystem.EnhancedTouch.Touch.activeTouches.Add(new UnityEngine.InputSystem.EnhancedTouch.Touch{screenPosition=p,phase=ph,touchId=1});F(1);UnityEngine.InputSystem.EnhancedTouch.Touch.activeTouches.Clear();}
 public static void Touches(params Vector2[] p){T(UnityEngine.InputSystem.TouchPhase.Began,p[0]);foreach(var q in p.Skip(1))T(UnityEngine.InputSystem.TouchPhase.Moved,q);T(UnityEngine.InputSystem.TouchPhase.Ended,p[^1]);}
 public static void TapWorld(Vector3 w)=>Tap(FarmCameraController.Instance.ToScreen(w));
 public static bool Press(string text){foreach(var b in Engine.All().Where(g=>g.activeInHierarchy).SelectMany(g=>g.comps).OfType<Button>().ToArray()){var l=b.GetComponentInChildren<TMPro.TextMeshProUGUI>();if(l!=null&&l.text==text&&b.interactable){b.onClick.Invoke();F(2);return true;}}return false;}
 public static void Talk(){for(int i=0;i<4000&&(DialogueSystem.Busy);i++){var b=Engine.All().Where(g=>g.name=="Tippfläche"&&g.activeInHierarchy).Select(g=>g.GetComponent<Button>()).FirstOrDefault();if(b!=null)b.onClick.Invoke();F(1);}}
 public static void Report(){foreach(var e in Engine.errors.Distinct().Take(25))Console.WriteLine("FEHLER "+e.Substring(0,Math.Min(900,e.Length)));foreach(var c in Draw.cut.Take(60))Console.WriteLine("TEXT "+c);Console.WriteLine($"fertig fehler={Engine.errors.Count} warn={Debug.warn} text={Draw.cut.Count}");}
 public static void Main(string[] a){Engine.OnLoad=Load;Size(1920,1080);if(Array.IndexOf(a,"breit")>0)Size(2400,1080);Big=Array.IndexOf(a,"gross")>0;System.IO.Directory.CreateDirectory(Application.persistentDataPath);foreach(var f in System.IO.Directory.GetFiles(Application.persistentDataPath))System.IO.File.Delete(f);
  if(a[0]=="lauf")Walk.Run();else if(a[0]=="start")Start_.Run();else if(a[0]=="ui")UiTour.Run("");else Bot.Run(int.Parse(a[1])); Report();}
}
static class Start_{public static void Run(){ var P=typeof(Prog); UnityEngine.SceneManagement.SceneManager.cur="MainMenu"; Prog.Load("MainMenu");Prog.F(40);Prog.Shot("01_menu"); Prog.Press("Spielen");Prog.F(170);Prog.Shot("02_brief");Prog.Press("Ins Erdbeertal");Prog.F(40);Prog.Shot("03_dialog");Prog.Talk();Prog.F(60);Prog.Shot("04_hof");
  var plot=GameManager.Save.objects.First(CropSystem.IsEmpty);Prog.TapWorld(FarmGridManager.WorldOf(plot));Prog.F(20);Prog.Shot("05_ring");Prog.Press("Säen");Prog.F(90);Prog.Shot("06_gesaet"); Console.WriteLine("Beet: "+plot.crop); }}


