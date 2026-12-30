using System; using System.Collections.Generic; using System.IO; using System.Linq; using System.Text; using System.Text.Json; using System.Text.Json.Nodes; using UnityEngine; using HeikesMaerchenhof; using Sim;
// Lädt einen Spielstand aus einer älteren Version, vergleicht jeden Wert und spielt danach ein Stück weiter.
// Aufruf: sim alt <Ordner mit savegame.json> [Minuten seit dem letzten Speichern] [bild]
static class Altstand{
 static int bad; static SaveData S=>GameManager.Save;
 static void Bad(string t){bad++;Console.WriteLine("VERLUST "+t);}
 static void Same(JsonNode a,JsonNode b,string p){
  if(a is JsonObject o){foreach(var k in o){if(b is not JsonObject bo||!bo.ContainsKey(k.Key)){Bad(p+"."+k.Key+" fehlt");continue;}Same(k.Value,bo[k.Key],p+"."+k.Key);}return;}
  if(a is JsonArray x){if(b is not JsonArray y||y.Count<x.Count){Bad(p+" ist kürzer geworden");return;}for(int i=0;i<x.Count;i++)Same(x[i],y[i],p+"["+i+"]");return;}
  if((a?.ToJsonString()??"")!=(b?.ToJsonString()??""))Bad(p+": "+a+" -> "+b);}
 static JsonNode Json(SaveData s)=>JsonNode.Parse(JsonUtility.ToJson(s));
 public static void Run(string dir,int minutes,bool shot){
  string raw=File.ReadAllText(Path.Combine(dir,"savegame.json"),Encoding.UTF8);var old=JsonNode.Parse(raw.Split('|',3)[2]);
  string work=Path.Combine(Path.GetTempPath(),"altstand_"+Guid.NewGuid().ToString("N"));Directory.CreateDirectory(work);File.Copy(Path.Combine(dir,"savegame.json"),Path.Combine(work,"savegame.json"));SaveManager.Folder=work;
  long last=(long)old["lastSaved"];GameTime.TestOffset=last+minutes*60-DateTimeOffset.UtcNow.ToUnixTimeSeconds();
  // 1. Direkt nach dem Laden muss jeder alte Wert unverändert da sein.
  GameManager.EnsureSave();Same(old,Json(S),"");
  if(S.created!=(long)old["created"])Bad("Ein neues Spiel wurde begonnen!");
  // 2. Hof öffnen und Heimkehr abwarten: nichts vom Besitz darf verschwinden.
  var before=JsonUtility.FromJson<SaveData>(old.ToJsonString());int finds=0;
  UnityEngine.SceneManagement.SceneManager.cur="FarmGameplay";Prog.Load("FarmGameplay");
  for(int i=0;i<12;i++){Prog.F(20);if(shot&&i==1)Prog.Shot("alt_"+Path.GetFileName(dir)+"_a");Prog.Talk();foreach(var w in Engine.All().SelectMany(g=>g.comps).OfType<UIWindow>().ToArray())if(w.IsOpen)w.Close();}
  if(shot){Prog.F(40);Prog.Shot("alt_"+Path.GetFileName(dir)+"_b");}
  if(S.taler<before.taler||S.stars<before.stars||S.level<before.level||S.chapter<before.chapter)Bad($"Geldbeutel oder Fortschritt: {before.taler}/{before.stars}/{before.level}/{before.chapter} -> {S.taler}/{S.stars}/{S.level}/{S.chapter}");
  if(S.chapter==before.chapter&&S.questIndex<before.questIndex)Bad("Aufgabe zurückgesprungen");
  foreach(var i in before.inventory)if(InventoryManager.Count(i.id)<i.count)Bad("Scheune: "+i.id+" "+i.count+" -> "+InventoryManager.Count(i.id));
  foreach(var o in before.objects){var n=S.objects.Find(x=>x.uid==o.uid);if(n==null||n.id!=o.id||n.zone!=o.zone||n.gx!=o.gx||n.gy!=o.gy||n.level!=o.level||n.rotated!=o.rotated||n.crop!=o.crop)Bad("Hof: "+o.id+" "+o.uid);}
  foreach(var i in before.storage.GroupBy(x=>x.id))if(FarmGridManager.StoredCount(i.Key)<i.Sum(x=>x.count))Bad("Lager: "+i.Key);
  foreach(var z in before.zones){var n=S.zones.Find(x=>x.id==z.id);if(n.open!=z.open||z.freeParcels.Any(p=>!n.freeParcels.Contains(p)))Bad("Gebiet "+z.id);}
  foreach(var f in before.friends){var n=S.friends.Find(x=>x.id==f.id);if(n.hearts<f.hearts||n.episodes<f.episodes)Bad("Freund "+f.id);}
  foreach(var r in before.repairs)if(!S.repairs.Contains(r))Bad("Reparatur "+r);
  foreach(var o in S.objects)if(ForageSystem.IsFind(o))finds++;
  if(S.uidsDouble())Bad("Nummer doppelt vergeben");
  // 3. Jedes Fenster einmal öffnen, danach normal weiterspielen.
  foreach(var w in Engine.All().SelectMany(g=>g.comps).OfType<UIWindow>().Where(w=>w is ShopUI or BarnUI or OrdersUI or FriendsUI or HelferUI or ZoneMapUI or ProfileUI or SettingsUI or AdventUI).ToArray()){w.Open();Prog.F(3);w.Close();Prog.F(2);Prog.Talk();}
  for(int t=0;t<7;t++){QuestBookUI.Instance.OpenTab(t);Prog.F(2);UIWindow.CloseAll();Prog.F(2);}
  int ch=S.chapter,qi=S.questIndex,lv=S.level;Bot.Continue(260);
  // 4. Speichern, neu lesen, Sicherungscode.
  if(!SaveManager.Write(S))Bad("Speichern ging nicht");Same(Json(S),Json(SaveManager.Read()),"neu");
  if(SaveManager.ImportCode(Convert.ToBase64String(Encoding.UTF8.GetBytes(raw)))==null)Bad("Alter Sicherungscode wird nicht angenommen");
  Directory.Delete(work,true);
  Console.WriteLine($"{Path.GetFileName(dir)} nach {minutes} Min.: Verluste {bad}, Fundstellen {finds}, Kapitel {ch}.{qi} Stufe {lv} -> {S.chapter}.{S.questIndex} Stufe {S.level}");}
 static bool uidsDouble(this SaveData s)=>s.objects.Select(o=>o.uid).Distinct().Count()!=s.objects.Count;
}
