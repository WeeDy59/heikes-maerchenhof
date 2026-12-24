using System; using System.Collections.Generic; using System.Linq; using UnityEngine; using HeikesMaerchenhof; using Sim;
static class UiTour{
 static void Give(){var s=GameManager.Save; s.letterRead=true; s.level=36; s.taler=250000; s.stars=60; s.chapter=8;s.questIndex=2; s.repairs.AddRange(new[]{"brunnen","bruecke","quelle"}); foreach(var i in GameDatabase.Items.items)InventoryManager.Add(i.id,25+i.id.Length); foreach(var z in s.zones){z.open=true;z.freeParcels=new List<int>{0,1,2,3,4,5,6,7,8,9,10};}
  s.objects.RemoveAll(o=>o.id.StartsWith("obst_")); s.diaryPages=9; s.friends[0].hearts=6;s.friends[1].hearts=3;s.friends[1].episodes=1; GameManager.Count("harvest",512);GameManager.Count("water",300);GameManager.Count("pet",44);GameManager.Count("order",12);GameManager.Count("land",9);
  var c=GameDatabase.Crops.crops;int k=0;
  for(int gx=0;gx<4;gx++)for(int gy=0;gy<4;gy++){var d=BuildCatalog.Get("plot_1x1");int x,y;if(FarmGridManager.FindSpot(d,1,new Vector2(0.5f,-3.5f),out x,out y)){var o=FarmGridManager.Place(d,1,x,y,false);if(o==null)continue;o.crop=c[k%c.Count].id;k++;o.start=GameTime.Now-1000;o.ready=GameTime.Now+(k%4==0?-5:k%4*600);o.watered=k%3==0;}}
  var pos=new Dictionary<string,Vector2>{{"muehle",new(4.5f,1.8f)},{"scheune",new(-7.5f,-1)},{"stand",new(6.5f,3.2f)},{"ws_baeckerei",new(-2,3)},{"stall_huhn",new(-6,-4.5f)},{"stall_kuh",new(-9,2)},{"stall_schaf",new(7,-2)},{"stall_schwein",new(9,-4)},{"stall_pony",new(4,-6)},{"markt",new(9.5f,2)},{"kompost",new(-3,-6)}};
  foreach(var p in pos){var d=BuildCatalog.Get(p.Key);if(d==null){Console.WriteLine("? "+p.Key);continue;}int x,y;if(FarmGridManager.FindSpot(d,1,p.Value,out x,out y)){var o=FarmGridManager.Place(d,1,x,y,false);if(o==null)Console.WriteLine("nicht: "+p.Key+" "+FarmGridManager.WhyNot(d));}}
  foreach(var t in GameDatabase.Trees.trees.Take(7)){var d=BuildCatalog.Get("baum_"+t.id);int x,y;if(FarmGridManager.FindSpot(d,1,new Vector2(-10+k%9,-6.5f),out x,out y)){var o=FarmGridManager.Place(d,1,x,y,false);k+=2;if(o!=null&&k%4<2)o.ready=GameTime.Now-1;}}
  foreach(var t in GameDatabase.Decorations.decorations){var d=BuildCatalog.Get("deco_"+t.id)??BuildCatalog.Get("deko_"+t.id);if(d==null){Console.WriteLine("? deko "+t.id);continue;}int zone=4;int x,y;if(FarmGridManager.FindSpot(d,zone,new Vector2(k*7%19-9,k*5%9-6),out x,out y)){s.currentZone=zone;FarmGridManager.Place(d,zone,x,y,false);k++;}}
  foreach(var t in GameDatabase.Animals.animals.Skip(5)){var d=BuildCatalog.Get("stall_"+t.id);int x,y;if(FarmGridManager.FindSpot(d,5,new Vector2(k*7%17-8,k*5%9-6),out x,out y)){s.currentZone=5;FarmGridManager.Place(d,5,x,y,false);k++;}}
  foreach(var t in GameDatabase.Workshops.workshops){var d=BuildCatalog.Get(t.id);if(d==null||s.objects.Exists(o=>o.id==t.id))continue;int x,y;if(FarmGridManager.FindSpot(d,2,new Vector2(k*7%17-8,k*5%9-6),out x,out y)){s.currentZone=2;FarmGridManager.Place(d,2,x,y,false);k++;}}
  foreach(var t in GameDatabase.Trees.trees){var d=BuildCatalog.Get("baum_"+t.id);int x,y;if(FarmGridManager.FindSpot(d,6,new Vector2(k*7%17-8,k*5%9-6),out x,out y)){s.currentZone=6;var o=FarmGridManager.Place(d,6,x,y,false);if(o!=null)o.ready=GameTime.Now-1;k++;}}
  foreach(var cr in c){var d=BuildCatalog.Get("plot_1x1");int x,y;if(FarmGridManager.FindSpot(d,3,new Vector2(0,-2),out x,out y)){s.currentZone=3;var o=FarmGridManager.Place(d,3,x,y,false);if(o!=null){o.crop=cr.id;o.ready=GameTime.Now-1;}}}
  s.currentZone=1; EventBus.RaiseWallet();EventBus.RaiseInventory(); }
 public static void Run(string only){ bool full=only=="";
  GameTime.TestOffset=0; UnityEngine.SceneManagement.SceneManager.cur="FarmGameplay";GameManager.EnsureSave();GameManager.Save.settings.alwaysSunny=true;GameManager.Save.strawHat=true;GameManager.Save.settings.bigFont=Prog.Big; Prog.Load("FarmGameplay");GameManager.Save.letterRead=true;Prog.F(2);Give();ZoneManager.Instance.Show(1);Prog.F(400);
  for(int i=0;i<6;i++){Prog.Talk();foreach(var w in Engine.All().SelectMany(g=>g.comps).OfType<UIWindow>().ToArray())if(w.IsOpen)w.Close();Prog.F(20);}
  void S(string n){if(full||n.Contains(only)){Prog.F(25);Prog.Shot(n);}} void C(){UIWindow.CloseAll();Prog.F(12);Prog.Talk();}
  FarmCameraController.Instance.CenterOn(new Vector2(0,-1),false);S("10_hof");
  for(int z=2;z<=6;z++){ZoneManager.Instance.Show(z);FarmCameraController.Instance.CenterOn(new Vector2(0,0),false);FarmCameraController.Instance.Cam.orthographicSize=6.6f;HeikeController.Instance.Teleport(new Vector2(0,-1));Prog.F(20);S("1"+z+"_zone");}
  FarmCameraController.Instance.Cam.orthographicSize=4.1f;ZoneManager.Instance.Show(1);Prog.F(5);
  for(int t=0;t<7;t++){ShopUI.Instance.OpenTab(t);S("2"+t+"_laden");C();}
  BarnUI.Instance.Open();Prog.F(3);var cards=Engine.All().Where(g=>g.name=="ui_card"&&g.activeInHierarchy&&g.GetComponent<UnityEngine.UI.Button>()!=null).ToArray();cards[3].GetComponent<UnityEngine.UI.Button>().onClick.Invoke();S("30_scheune");C();
  var ob=GameManager.Save.objects;MillUI.Instance.OpenFor(ob.First(o=>o.id=="muehle"));Prog.Press("Mahlen");Prog.Press("Mahlen");S("31_muehle");C(); WorkshopUI.Instance.OpenFor(ob.First(o=>o.id.StartsWith("ws_")));S("32_werkstatt");C();
  ObjectInfoUI.Instance.OpenFor(ob.First(o=>o.id=="stall_huhn"));S("33_stall");C();ObjectInfoUI.Instance.OpenFor(ob.First(o=>o.id=="haus"));S("34_haus");C();ObjectInfoUI.Instance.OpenFor(ob.First(o=>o.id.StartsWith("baum_")));S("35_baum");C();
  SeedPickerUI.Instance.OpenFor(null);S("36_saat");C();SeedPickerUI.Instance.OpenFertilizer(null);S("37_duenger");C();
  GameManager.Save.orders.Clear();for(int i=0;i<4;i++)GameManager.Save.orders.Add(CustomerOrderSystem.Create());OrdersUI.Instance.Open();S("38_kunden");C();
  QuestManager.Tick();for(int i=0;i<3;i++){GameManager.Save.nextSideQuest=1;QuestManager.Tick();}if(GameManager.Save.sideQuests.Count>0)GameManager.Save.sideQuests[0].finished=true;for(int t=0;t<6;t++){QuestBookUI.Instance.OpenTab(t);S("4"+t+"_buch");C();}
  FriendsUI.Instance.OpenFor("fridolin");S("50_freunde");C();ZoneMapUI.Instance.Open();S("51_karte");C();GiftUI.Instance.Open();S("52_geschenk");C();ProfileUI.Instance.Open();S("53_profil");C();SettingsUI.Instance.Open();S("54_einstellungen");
  Engine.All().SelectMany(g=>g.comps).OfType<UnityEngine.UI.ScrollRect>().First(r=>r.gameObject.activeInHierarchy).verticalNormalizedPosition=0;S("55_einstellungen2");C();
  EventBus.RaiseLevelUp(12);Prog.F(40);S("56_level");C();StoryManager.RewardPresenter("Aufgabe geschafft!","Der stille Brunnen",120,2,45);Prog.F(20);S("57_belohnung");C();
  GameTime.TestOffset+=9000;WelcomeBackPopup.Instance.CheckReturn();S("58_zurueck");C();GameTime.TestOffset-=9000;UpdatePopupUI.Instance.Show("1.1.0","- Neue Rezepte\n- Noch mehr Blumen","x");S("59_update");C();
  ConfirmPopup.AskRepair("sternwarte");S("60_reparatur");C();LetterUI.Show(GameDatabase.Events.events[1].letter);S("61_brief");C();
  DialogueSystem.Play("Test",GameDatabase.Friend("berta").episodes[0].lines);Prog.F(30);Prog.Tap(new Vector2(900,300));S("62_dialog");Prog.Tap(new Vector2(900,300));Prog.Tap(new Vector2(900,300));Prog.Tap(new Vector2(900,300));S("63_dialog");C();
  BuildMode.Instance.StartBuild(BuildCatalog.Get("stall_huhn"));S("64_bauen");BuildMode.Instance.Cancel();
 }}
