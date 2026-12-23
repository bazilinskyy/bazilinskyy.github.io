---
title: "Publications"
description: "Searchable list of peer-reviewed papers, preprints and theses on automated driving, eHMI design, human factors and multi-agent traffic interaction."
layout: gridlay
image: /images/previews/publications.jpg
permalink: /p/
---

{%- comment -%}
Output per year, drawn at build time so it costs no library and no script.
Bar heights are relative to the busiest year; each bar links to its heading.
{%- endcomment -%}
{%- assign peak = 0 -%}
{%- assign shown = 0 -%}
{%- assign dated = 0 -%}
{%- for y in site.data.years -%}
  {%- assign of_year = site.publications | where: "year", y.year -%}
  {%- comment -%}no "and" inside where_exp: GitHub Pages runs Jekyll 3{%- endcomment -%}
  {%- assign n_pre = of_year | where_exp: "p", "p.tags contains 'preprint'" | size -%}
  {%- assign n_keep = of_year | where: "working", false | size -%}
  {%- assign n = of_year | size | minus: n_pre | plus: n_keep -%}
  {%- if n > 0 -%}
    {%- assign shown = shown | plus: 1 -%}
    {%- assign dated = dated | plus: n -%}
    {%- if n > peak -%}{%- assign peak = n -%}{%- endif -%}
  {%- endif -%}
{%- endfor -%}
{%- comment -%}preprints and anything without a year are working documents; working: false keeps a preprint under its year{%- endcomment -%}
{%- assign undated = site.publications | size | minus: dated -%}
{%- if undated > 0 -%}
  {%- assign shown = shown | plus: 1 -%}
  {%- if undated > peak -%}{%- assign peak = undated -%}{%- endif -%}
{%- endif -%}
{%- assign step = 34 -%}
{%- assign chartw = shown | times: step -%}
{%- assign ordered = site.data.years | reverse -%}
{%- assign thumbs = site.static_files | where_exp: "f", "f.path contains '/images/thumbs/'" | map: "basename" -%}

# Publications

<div markdown="0" class="pub-chart-wrap">
<svg markdown="0" class="pub-chart" width="{{ chartw }}" height="118" viewBox="0 0 {{ chartw }} 118" role="img" aria-label="Publications per year, peaking at {{ peak }}">
{% assign i = 0 %}{% for y in ordered %}{% assign of_year = site.publications | where: "year", y.year %}{% assign n_pre = of_year | where_exp: "p", "p.tags contains 'preprint'" | size %}{% assign n_keep = of_year | where: "working", false | size %}{% assign n = of_year | size | minus: n_pre | plus: n_keep %}{% if n > 0 %}{% assign h = n | times: 88 | divided_by: peak %}{% assign x = i | times: step %}<a href="#{{ y.year }}"><title>{{ y.year }}: {{ n }} publication{% if n != 1 %}s{% endif %}</title><rect class="pub-chart-hit" x="{{ x }}" y="0" width="{{ step }}" height="118"></rect><text class="pub-chart-n" x="{{ x | plus: 17 }}" y="{{ 96 | minus: h }}">{{ n }}</text><rect class="pub-chart-bar" x="{{ x | plus: 4 }}" y="{{ 100 | minus: h }}" width="{{ step | minus: 8 }}" height="{{ h }}" rx="2"></rect><text class="pub-chart-y" x="{{ x | plus: 17 }}" y="114">{{ y.year }}</text></a>{% assign i = i | plus: 1 %}{% endif %}{% endfor %}{% if undated > 0 %}{% assign h = undated | times: 88 | divided_by: peak %}{% assign x = i | times: step %}<a href="#working-documents"><title>Working documents: {{ undated }} publication{% if undated != 1 %}s{% endif %}</title><rect class="pub-chart-hit" x="{{ x }}" y="0" width="{{ step }}" height="118"></rect><text class="pub-chart-n" x="{{ x | plus: 17 }}" y="{{ 96 | minus: h }}">{{ undated }}</text><rect class="pub-chart-bar pub-chart-wd" x="{{ x | plus: 4 }}" y="{{ 100 | minus: h }}" width="{{ step | minus: 8 }}" height="{{ h }}" rx="2"></rect><text class="pub-chart-y" x="{{ x | plus: 17 }}" y="114">WD</text></a>{% endif %}
</svg>
</div>
<script>(function (w) { w.scrollLeft = w.scrollWidth; })(document.currentScript.previousElementSibling);  // newest years in view on phones</script>

<div id="pub-filters">
<div class="filter-group">
  <span class="filter-label">Search</span>
  <input type="search" id="pub-search" placeholder="title, author, venue, year…" aria-label="Search publications" autocomplete="off" />
</div>
<div class="filter-group">
  <span class="filter-label">Type</span>
  <button class="filter-btn active" data-filter="all">All</button>
  <button class="filter-btn" data-filter="conference">Conference</button>
  <button class="filter-btn" data-filter="journal">Journal</button>
  <!-- <button class="filter-btn" data-filter="poster">Poster</button> -->
  <button class="filter-btn" data-filter="preprint">Preprint</button>
  <button class="filter-btn" data-filter="thesis">Thesis</button>
</div>
<div class="filter-group">
  <span class="filter-label">Method</span>
  <button class="filter-btn active" data-filter="all">All</button>
  <button class="filter-btn" data-filter="artificial-intelligence">Artificial intelligence</button>
  <button class="filter-btn" data-filter="computer-vision">Computer vision</button>
  <button class="filter-btn" data-filter="crowdsourcing">Crowdsourcing</button>
  <button class="filter-btn" data-filter="dashcam">Dashcam</button>
  <button class="filter-btn" data-filter="design">Design</button>
  <button class="filter-btn" data-filter="diary">Diary</button>
  <button class="filter-btn" data-filter="extended-reality">Extended reality</button>
  <button class="filter-btn" data-filter="eye-tracking">Eye tracking</button>
  <button class="filter-btn" data-filter="interview">Interview</button>
  <button class="filter-btn" data-filter="lab">Lab</button>
  <button class="filter-btn" data-filter="meta">Meta</button>
  <button class="filter-btn" data-filter="naturalistic">Naturalistic</button>
  <button class="filter-btn" data-filter="on-road">On-road</button>
  <button class="filter-btn" data-filter="sensor">Sensor</button>
  <button class="filter-btn" data-filter="simulator">Simulator</button>
  <button class="filter-btn" data-filter="survey">Survey</button>
  <button class="filter-btn" data-filter="virtual-reality">Virtual reality</button>
  <button class="filter-btn" data-filter="wizard-of-oz">Wizard of Oz</button>
  <button class="filter-btn" data-filter="workshop">Workshop</button>
</div>
<div class="filter-group">
  <span class="filter-label">User</span>
  <button class="filter-btn active" data-filter="all">All</button>
  <button class="filter-btn" data-filter="bystander">Bystander</button>
  <button class="filter-btn" data-filter="cyclist">Cyclist</button>
  <button class="filter-btn" data-filter="driver">Driver</button>
  <button class="filter-btn" data-filter="motorcyclist">Motorcyclist</button>
  <button class="filter-btn" data-filter="passenger">Passenger</button>
  <button class="filter-btn" data-filter="pedestrian">Pedestrian</button>
</div>
<div class="filter-group">
  <span class="filter-label">Topic</span>
  <button class="filter-btn active" data-filter="all">All</button>
  <button class="filter-btn" data-filter="automated-driving">Automated driving</button>
  <button class="filter-btn" data-filter="computer-science">Computer science</button>
  <button class="filter-btn" data-filter="dataset">Dataset</button>
  <button class="filter-btn" data-filter="drone">Drones</button>
  <button class="filter-btn" data-filter="ehmi">eHMI</button>
  <button class="filter-btn" data-filter="electric-vehicles">Electric vehicles</button>
  <button class="filter-btn" data-filter="haptic">Haptic</button>
  <button class="filter-btn" data-filter="ihmi">iHMI</button>
  <button class="filter-btn" data-filter="multi-agent">Multi-agent</button>
  <button class="filter-btn" data-filter="open-science">Open science</button>
  <button class="filter-btn" data-filter="robotics">Robotics</button>
  <button class="filter-btn" data-filter="sound">Sound</button>
  <button class="filter-btn" data-filter="takeover">Takeover</button>
  <button class="filter-btn" data-filter="trust">Trust</button>
  <button class="filter-btn" data-filter="uncertainty">Uncertainty</button>
  <button class="filter-btn" data-filter="visual">Visual</button>
</div>
<div class="filter-group">
  <button class="filter-btn" id="reset-filters">Reset filters</button>
  <span id="pub-count"></span>
</div>
</div>

{% if undated > 0 %}
## Working documents
{% endif %}

{% for publi in site.publications %}

{% assign pdfpresent = false %}
{% if publi.pdf %}
{% assign pdfpresent = true %}
{% assign pdffile = publi.pdf | append: ".pdf" %}
{% endif %}

{% assign working = true %}{% if publi.year %}{% unless publi.tags contains 'preprint' and publi.working != false %}{% assign working = false %}{% endunless %}{% endif %}
{% if working %}
{% assign bibpresent = false %}
{% if publi.pdf %}
{% assign bibpresent = true %}
{% assign bibfile = publi.pdf | append: ".txt" %}
{% endif %}

{% assign tag_string = publi.tags | join: " " | downcase %}

<div class="well-sm publication-entry" data-tags="{{ tag_string }}">
<ul class="flex-container">
<li class="flex-item1">
{% if publi.image %}
{% include pub-thumb.html publi=publi %}
{% endif %}
</li>
<li class="flex-item2">
{% if publi.pdf %}<a href="{{ site.baseurl }}/p/{{ publi.pdf }}" target="_blank">{% endif %}<strong class="pub-title">{{ publi.title }}</strong>{% if publi.pdf %}</a>{% endif %} {% if publi.tags %}{% for tag in publi.tags %}<span class="pub-tag {{ tag | downcase }}">{{ tag }}</span>{% endfor %}{% endif %}<br/>
<span class="pub-authors">{{ publi.authors }}</span><br/>
<em class="pub-venue">{{ publi.display }}</em>{% if publi.year %} (<span class="pub-year">{{publi.year}}</span>){% endif %}<br/>
{% if publi.abstract %}<a data-bs-toggle="collapse" href="#{{publi.image | remove: '.jpg'}}" class="btn-abstract" role="button" aria-expanded="false" aria-controls="{{publi.image | remove: '.jpg'}}">ABSTRACT</a>{% endif %}
{% if bibpresent == true %}<a data-bs-toggle="collapse" href="#{{publi.pdf}}2" class="btn-bib" role="button" aria-expanded="false" aria-controls="{{publi.pdf}}2">CITE</a>{% endif %}
{% if pdfpresent == true %}<a href="{{ site.baseurl }}/p/{{ pdffile }}" target="_blank"><button class="btn-pdf">PDF</button></a>{% endif %}
{% if publi.doi %}<a href="https://doi.org/{{ publi.doi }}" target="_blank"><button class="btn-doi">DOI</button></a>{% endif %}
{% if publi.arxiv %}<a href="https://arxiv.org/abs/{{ publi.arxiv }}" target="_blank"><button class="btn-arxiv">ARXIV</button></a>{% endif %}
{% if publi.code %}<a href="{{ publi.code }}" target="_blank"><button class="btn-code">CODE</button></a>{% endif %}
{% if publi.suppmat %}<a href="{{ publi.suppmat }}" target="_blank"><button class="btn-suppmat">SUPPLEMENT</button></a>{% endif %}
{% if publi.abstract %}
<div class="collapse" id="{{publi.image | remove: '.jpg'}}"><div class="well-abstract" data-abs="{{publi.image | remove: '.jpg'}}"></div></div>
{% endif %}
{% if bibpresent == true %}
<div class="collapse" id="{{publi.pdf}}2"><div class="well-bib">
<button class="btn-copy" type="button">Copy</button>
<pre class="bib-text" data-src="{{site.baseurl}}/p/{{publi.pdf}}.txt"></pre>
</div></div>
{% endif %}
</li>
</ul>
</div>
{% endif %}
{% endfor %}

{% if site.group_pub_by_year == true %}{% else %}
## Journal papers and proceedings
{% endif %}

{% for myyear in site.data.years %}

{% assign yeartest = false %}
{% for publi in site.publications %}
{% if publi.year == myyear.year %}{% unless publi.tags contains 'preprint' and publi.working != false %}
{% assign yeartest = true %}
{% endunless %}{% endif %}
{% endfor %}

{% if site.group_pub_by_year == true %}
{% if yeartest == true %}
## {{ myyear.year }}
{% endif %}
{% endif %}

{% for publi in site.publications %}

{% assign pdfpresent = false %}
{% if publi.pdf %}
{% assign pdfpresent = true %}
{% assign pdffile = publi.pdf | append: ".pdf" %}
{% endif %}

{% assign in_year = false %}{% if publi.year == myyear.year %}{% unless publi.tags contains 'preprint' and publi.working != false %}{% assign in_year = true %}{% endunless %}{% endif %}
{% if in_year %}
{% assign bibpresent = false %}
{% if publi.pdf %}
{% assign bibpresent = true %}
{% assign bibfile = publi.pdf | append: ".txt" %}
{% endif %}

{% assign tag_string = publi.tags | join: " " | downcase %}

<div class="well-sm publication-entry" data-tags="{{ tag_string }}">
<ul class="flex-container">
<li class="flex-item1">
{% if publi.image %}
{% include pub-thumb.html publi=publi %}
{% endif %}
</li>
<li class="flex-item2">
{% if publi.pdf %}<a href="{{ site.baseurl }}/p/{{ publi.pdf }}" target="_blank">{% endif %}<strong class="pub-title">{{ publi.title }}</strong>{% if publi.pdf %}</a>{% endif %} {% if publi.tags %}{% for tag in publi.tags %}<span class="pub-tag {{ tag | downcase }}">{{ tag }}</span>{% endfor %}{% endif %}<br />
<span class="pub-authors">{{ publi.authors }}</span><br />
<em class="pub-venue">{{ publi.display }}</em>{% if publi.year %} (<span class="pub-year">{{publi.year}}</span>){% endif %}<br/>
{% if publi.abstract %}<a data-bs-toggle="collapse" href="#{{publi.image | remove: '.jpg'}}" class="btn-abstract" role="button" aria-expanded="false" aria-controls="{{publi.image | remove: '.jpg'}}">ABSTRACT</a>{% endif %}
{% if bibpresent == true %}<a data-bs-toggle="collapse" href="#{{publi.pdf}}2" class="btn-bib" role="button" aria-expanded="false" aria-controls="{{publi.pdf}}2">CITE</a>{% endif %}
{% if pdfpresent == true %}<a href="{{ site.baseurl }}/p/{{ pdffile }}" target="_blank"><button class="btn-pdf">PDF</button></a>{% endif %}
{% if publi.doi %}<a href="https://doi.org/{{ publi.doi }}" target="_blank"><button class="btn-doi">DOI</button></a>{% endif %}
{% if publi.arxiv %}<a href="https://arxiv.org/abs/{{ publi.arxiv }}" target="_blank"><button class="btn-arxiv">ARXIV</button></a>{% endif %}
{% if publi.code %}<a href="{{ publi.code }}" target="_blank"><button class="btn-code">CODE</button></a>{% endif %}
{% if publi.suppmat %}<a href="{{ publi.suppmat }}" target="_blank"><button class="btn-suppmat">SUPPLEMENT</button></a>{% endif %}
{% if publi.abstract %}
<br/>
<div class="collapse" id="{{publi.image | remove: '.jpg'}}"><div class="well-abstract" data-abs="{{publi.image | remove: '.jpg'}}"></div></div>
{% endif %}
{% if bibpresent == true %}
<div class="collapse" id="{{publi.image | remove: '.jpg'}}2"><div class="well-bib">
<button class="btn-copy" type="button">Copy</button>
<pre class="bib-text" data-src="{{site.baseurl}}/p/{{publi.image | remove: '.jpg'}}.txt"></pre>
</div></div>
{% endif %}
</li>
</ul>
</div>
{% endif %}
{% endfor %}

{% endfor %}

Download all papers in bib file <a href="{{ site.baseurl }}/p/bazilinskyy.bib">here</a>.

\* Joint first author.

{% if site.data.citation_stats %}
## Citations
<div class="rowl1" style="padding-top: 10px;" markdown="0">
{% include citation-chart.html %}
</div>
{% endif %}

<script>
(function () {
var groups = document.querySelectorAll('.filter-group');
var search = document.getElementById('pub-search');

// Cache the plain text of every highlightable field once so a keystroke never has
// to walk the DOM (abstracts once they arrive, see loadAbstracts). Each selector must wrap text only, since marking rewrites innerHTML.
var MARKABLE = '.pub-title, .pub-authors, .pub-venue, .pub-year, .pub-tag';
var entryData = new Map();
document.querySelectorAll('.publication-entry').forEach(function (entry) {
var abstractEl = entry.querySelector('.well-abstract');
var text = function (sel) { var el = entry.querySelector(sel); return el ? el.textContent : ''; };
entryData.set(entry, {
// what the search looks in: the visible title, authors, venue and year plus the tags
search: [text('.pub-title'), text('.pub-authors'), text('.pub-venue'), text('.pub-year'), entry.getAttribute('data-tags') || ''].join(' ').toLowerCase(),
fields: Array.prototype.map.call(entry.querySelectorAll(MARKABLE), field),
abstract: abstractEl ? field(abstractEl) : null,
abstractLower: abstractEl ? abstractEl.textContent.toLowerCase() : ''
});
});
function field(el) { return { el: el, text: el.textContent, sig: '' }; }
// The abstracts are not in the page (a third of its size): /p/abstracts.json is fetched the first
// time someone opens one or uses the search, then fills every box and the search index.
var loading = null;
function loadAbstracts() {
if (!loading) loading = fetch('{{ site.baseurl }}/p/abstracts.json').then(function (r) { return r.json(); }).then(function (d) {
document.querySelectorAll('.well-abstract[data-abs]').forEach(function (el) { el.innerHTML = d[el.getAttribute('data-abs')] || ''; });
entryData.forEach(function (data) {
if (!data.abstract) return;
data.abstract.text = data.abstract.el.textContent;
data.abstract.sig = '';
data.abstractLower = data.abstract.text.toLowerCase();
});
applyFilters();
}).catch(function () { loading = null; });
return loading;
}
document.querySelectorAll('.btn-abstract').forEach(function (a) { a.addEventListener('click', loadAbstracts); });
search.addEventListener('focus', loadAbstracts);
function escapeRe(s) { return s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); }
function escapeHtml(s) { return s.replace(/[&<>]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]; }); }
function mark(f, terms) {
var sig = terms.join('\u0000');
if (f.sig === sig) return;              // nothing changed for this field
f.sig = sig;
if (!terms.length) { f.el.textContent = f.text; return; }
var re = new RegExp('(' + terms.map(escapeRe).join('|') + ')', 'gi');
f.el.innerHTML = escapeHtml(f.text).replace(re, '<mark>$1</mark>');
}
// each group holds a Set of active filters; empty Set = "all"
var activeFilters = Array.from(groups).map(function () { return new Set(); });
function applyFilters() {
var required = [];
activeFilters.forEach(function (set) { set.forEach(function (f) { required.push(f); }); });
var terms = (search.value || '').trim().toLowerCase().split(/\s+/).filter(Boolean);
var entries = document.querySelectorAll('.publication-entry');
var visible = 0;
entries.forEach(function (entry) {
var tags = (entry.getAttribute('data-tags') || '').split(/\s+/).filter(Boolean);
var match = required.every(function (f) { return tags.indexOf(f) !== -1; });
var data = entryData.get(entry);
var fromAbstract = false;
if (match && terms.length) {
var haystack = data.search;
// all terms must appear, so "bazilinskyy ehmi" narrows rather than widens
match = terms.every(function (t) { return haystack.indexOf(t) !== -1 || data.abstractLower.indexOf(t) !== -1; });
// a term that only hit the abstract leaves no visible reason for the row,
// so open that abstract too
fromAbstract = match && terms.some(function (t) { return haystack.indexOf(t) === -1; });
}
var hits = (match && terms.length) ? terms : [];
data.fields.forEach(function (f) { mark(f, hits); });
if (data.abstract) {
mark(data.abstract, fromAbstract ? terms : []);
data.abstract.el.parentNode.classList.toggle('search-expanded', fromAbstract);
}
entry.classList.toggle('hidden', !match);
if (match) visible++;
});
var countEl = document.getElementById('pub-count');
if (countEl) countEl.textContent = visible + ' paper' + (visible !== 1 ? 's' : '');
document.querySelectorAll('h2').forEach(function (h2) {
if (h2.id === 'citations') return;      // not a group of papers: always shown
var hasPaper = false;
var el = h2.nextElementSibling;
while (el && el.tagName !== 'H2') {
if (el.classList.contains('publication-entry') && !el.classList.contains('hidden')) { hasPaper = true; break; }
el = el.nextElementSibling;
}
h2.style.display = hasPaper ? '' : 'none';
});
}
// The address bar mirrors the current view, so a filtered or searched page can
// be shared or bookmarked. Filter names are unique across the four groups, so
// one tags= list is enough to restore them.
function syncUrl() {
var tags = [];
activeFilters.forEach(function (set) { set.forEach(function (f) { tags.push(f); }); });
var params = new URLSearchParams();
if (search.value.trim()) params.set('q', search.value.trim());
if (tags.length) params.set('tags', tags.join(','));
var query = params.toString();
// replace rather than push: typing must not bury the previous page in history
history.replaceState(null, '', query ? location.pathname + '?' + query : location.pathname);
}
function readUrl() {
var params = new URLSearchParams(location.search);
search.value = params.get('q') || '';
var wanted = (params.get('tags') || '').split(',').filter(Boolean);
wanted.forEach(function (f) {
var btn = document.querySelector('.filter-btn[data-filter="' + CSS.escape(f) + '"]');
if (!btn) return;                       // a filter that no longer exists is ignored
var group = btn.closest('.filter-group');
activeFilters[Array.prototype.indexOf.call(groups, group)].add(f);
btn.classList.add('active');
});
groups.forEach(function (group, i) { syncAllBtn(group, activeFilters[i]); });
}
function syncAllBtn(group, set) {
var allBtn = group.querySelector('.filter-btn[data-filter="all"]');
if (allBtn) allBtn.classList.toggle('active', set.size === 0);
}
groups.forEach(function (group, groupIndex) {
var set = activeFilters[groupIndex];
group.querySelectorAll('.filter-btn[data-filter]').forEach(function (btn) {
btn.addEventListener('click', function () {
var f = btn.getAttribute('data-filter');
if (f === 'all') {
set.clear();
group.querySelectorAll('.filter-btn[data-filter]').forEach(function (b) { b.classList.remove('active'); });
} else {
if (set.has(f)) {
set.delete(f);
btn.classList.remove('active');
} else {
set.add(f);
btn.classList.add('active');
}
}
syncAllBtn(group, set);
syncUrl();
applyFilters();
});
});
});
search.addEventListener('input', function () { syncUrl(); applyFilters(); });
document.getElementById('reset-filters').addEventListener('click', function () {
search.value = '';
groups.forEach(function (group, i) {
activeFilters[i].clear();
group.querySelectorAll('.filter-btn[data-filter]').forEach(function (btn) {
btn.classList.toggle('active', btn.getAttribute('data-filter') === 'all');
});
});
syncUrl();
applyFilters();
});
readUrl();
applyFilters();
if (search.value.trim()) loadAbstracts();   // a shared link with ?q= searches the abstracts too
})();
</script>

{% include bibtex.html %}
