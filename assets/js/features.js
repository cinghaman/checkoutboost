/* Walkthroughs on /features/ pages. Each .demo has step buttons and a mock screen whose
   elements say on which steps they show: "2" exactly, "2+" from there on, "0-1" a range.
   data-show  appears/disappears      data-hl   violet ring        data-on  gets .is-on
   data-cls   "s1:1+ s2:2+" classes   data-cur  cursor clicks it   data-w   "0:30 2:100" bar width
   data-txt   "0:Text|2:Other"        data-type "2:Typed text" */
(function () {
  var calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  function at(rule, s) {
    return (rule || "").split(" ").some(function (r) {
      var m = r.match(/^(\d+)(\+|-(\d+))?$/);
      return m && (m[2] === "+" ? s >= +m[1] : m[3] ? s >= +m[1] && s <= +m[3] : s === +m[1]);
    });
  }
  function latest(map, s, sep) {
    var v = null;
    map.split(sep).forEach(function (p) { var i = p.indexOf(":"); if (+p.slice(0, i) <= s) v = p.slice(i + 1); });
    return v;
  }
  document.querySelectorAll(".demo").forEach(function (demo) {
    var steps = [].slice.call(demo.querySelectorAll(".demo__step"));
    var view = demo.querySelector(".stage__view"), cam = demo.querySelector(".stage__cam"), cursor = demo.querySelector(".stage__cursor");
    var play = demo.querySelector(".demo__play");
    var MS = 4200, step = 0, timers = [], auto, playing = false, seen = false;
    demo.style.setProperty("--demo-ms", MS + "ms");
    function all(a, f) { cam.querySelectorAll("[" + a + "]").forEach(function (el) { f(el, el.getAttribute(a)); }); }
    function apply(s, quick) {
      all("data-show", function (el, r) { el.classList.toggle("on", at(r, s)); });
      all("data-hl", function (el, r) { el.classList.toggle("hl", at(r, s)); });
      all("data-on", function (el, r) { el.classList.toggle("is-on", at(r, s)); });
      all("data-cls", function (el, r) { r.split(" ").forEach(function (p) { var q = p.split(":"); el.classList.toggle(q[0], at(q[1], s)); }); });
      all("data-w", function (el, r) { el.style.width = latest(r, s, " ") + "%"; });
      all("data-txt", function (el, r) { var v = latest(r, s, "|"); if (v !== null) el.textContent = v; });
      all("data-type", function (el, r) {
        var from = +r.split(":")[0], text = r.slice(r.indexOf(":") + 1);
        if (s !== from || quick || calm) { el.textContent = s >= from ? text : ""; return; }
        var n = 0; el.textContent = "";
        (function tick() { el.textContent = text.slice(0, ++n); if (n < text.length) timers.push(setTimeout(tick, 1100 / text.length)); })();
      });
    }
    function spot(el) {
      var x = el.offsetWidth / 2, y = el.offsetHeight / 2;
      for (; el && el !== cam; el = el.offsetParent) { x += el.offsetLeft; y += el.offsetTop; }
      return { x: x, y: y };
    }
    function find(a, s) { var hit = null; all(a, function (el, r) { if (!hit && at(r, s) && el.offsetWidth) hit = el; }); return hit; }
    function look(el) {
      var k = 1, p = el ? spot(el) : { x: 0, y: 0 };
      var x = Math.max(Math.min(view.clientWidth / 2 - p.x * k, 0), view.clientWidth * (1 - k));
      var y = Math.max(Math.min(view.clientHeight / 2 - p.y * k, 0), Math.min(0, view.clientHeight - cam.offsetHeight * k));
      cam.style.transform = "translate(" + x + "px," + y + "px) scale(" + k + ")";
    }
    function go(s, quick) {
      timers.forEach(clearTimeout); timers = []; clearTimeout(auto); step = s;
      steps.forEach(function (b, i) { i === s ? b.setAttribute("aria-current", "step") : b.removeAttribute("aria-current"); });
      var target = find("data-cur", s);
      if (quick || calm || !target) {
        apply(s, quick); cursor.classList.remove("is-seen");
        timers.push(setTimeout(function () { look(find("data-hl", s)); }, quick || calm ? 0 : 320));
      } else {
        apply(s - 1 < 0 ? 0 : s - 1, true);
        look(target);
        var p = spot(target);
        cursor.style.transform = "translate(" + p.x + "px," + p.y + "px)"; cursor.classList.add("is-seen");
        timers.push(setTimeout(function () { cursor.classList.remove("is-click"); void cursor.offsetWidth; cursor.classList.add("is-click"); apply(s); }, 900));
        timers.push(setTimeout(function () { look(find("data-hl", s) || target); }, 1500));
        timers.push(setTimeout(function () { cursor.classList.remove("is-seen"); }, 2100));
      }
      if (playing) auto = setTimeout(function () { go((s + 1) % steps.length); }, MS);
    }
    function set(on) {
      playing = on; demo.classList.toggle("is-playing", on);
      play.setAttribute("aria-label", on ? "Pause walkthrough" : "Play walkthrough");
      on ? go(step) : clearTimeout(auto);
    }
    steps.forEach(function (b, i) { b.addEventListener("click", function () { var was = playing; playing = false; demo.classList.remove("is-playing"); go(i); if (was) play.setAttribute("aria-label", "Play walkthrough"); }); });
    play.addEventListener("click", function () { seen = true; set(!playing); });
    demo.classList.add("is-set"); go(0, true); void demo.offsetWidth; demo.classList.remove("is-set");
    var paused = false;
    if ("IntersectionObserver" in window && !calm) new IntersectionObserver(function (e) {
      if (e[0].isIntersecting) { if (!seen || paused) { seen = true; paused = false; set(true); } }
      else if (playing) { paused = true; set(false); }
    }, { threshold: .35 }).observe(view);
    addEventListener("resize", function () { look(find("data-hl", step) || find("data-cur", step)); });
  });
})();
