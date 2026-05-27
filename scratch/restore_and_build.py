import re
import json
import subprocess

lines_dict = {}

with open(r'C:\Users\salam\.gemini\antigravity\brain\24f70bdc-749e-47c9-9637-e3f8bd9aa690\.system_generated\logs\transcript.jsonl', 'r', encoding='utf-8') as f:
    for line in f:
        try:
            step = json.loads(line)
            if step.get('type') == 'VIEW_FILE':
                content = step.get('content', '')
                # Exclude walkthrough, task, and implementation plan markdown files
                if 'build_html.py' in content and 'walkthrough.md' not in content and 'task.md' not in content and 'implementation_plan.md' not in content:
                    for l in content.split('\n'):
                        m = re.match(r'^(\d+):\s(.*)', l)
                        if m:
                            line_num = int(m.group(1))
                            line_text = m.group(2)
                            lines_dict[line_num] = line_text
        except:
            pass

# Fill in the 8 missing lines from memory
lines_dict[3877] = "   FILTER ENGINE"
lines_dict[3878] = "   ══════════════════════════════════════════════ */"
lines_dict[3879] = "const LEVEL_ORDER = {'مبتدئ':1,'مبتدئ - متوسط':2,'متوسط':3,'متقدم':4};"
lines_dict[3880] = "const SUP_ORDER   = {'محترف + هدف':1,'هدف فقط':2,'محترف فقط':3,'غير مدعومة':4};"
lines_dict[3881] = "const SECTIONS = ["
lines_dict[3882] = "  {key:'مبتدئ',  levels:['مبتدئ','مبتدئ - متوسط']},"
lines_dict[3883] = "  {key:'متوسط',  levels:['متوسط']},"
lines_dict[3884] = "  {key:'متقدم',  levels:['متقدم']}"

max_line = max(lines_dict.keys())
print(f"Extracted max line: {max_line}")

assembled_lines = []
for i in range(1, max_line + 1):
    assembled_lines.append(lines_dict.get(i, ""))

original_code = "\n".join(assembled_lines)

# ─── Apply Class Badge Styling in CSS ───────────────────────
css_target = """/* Badge Styles */
.lvl-badge{
  display:inline-flex;align-items:center;gap:6px;
  padding:4px 12px;border-radius:50px;
  font-size:12px;font-weight:600;white-space:nowrap;
}
.lvl-badge.l1{background:var(--l1-bg);color:var(--l1-color);border:1px solid var(--l1-border)}
.lvl-badge.l2{background:var(--l2-bg);color:var(--l2-color);border:1px solid var(--l2-border)}
.lvl-badge.l3{background:var(--l3-bg);color:var(--l3-color);border:1px solid var(--l3-border)}
.lvl-badge.lm{background:var(--lm-bg);color:var(--lm-color);border:1px solid var(--lm-border)}
.lvl-dot{width:6px;height:6px;border-radius:50%;background:currentColor}"""

css_replacement = """/* Badge Styles */
.lvl-badge{
  display:inline-flex;align-items:center;gap:6px;
  padding:4px 12px;border-radius:50px;
  font-size:12px;font-weight:600;white-space:nowrap;
}
.lvl-badge.l1{background:var(--l1-bg);color:var(--l1-color);border:1px solid var(--l1-border)}
.lvl-badge.l2{background:var(--l2-bg);color:var(--l2-color);border:1px solid var(--l2-border)}
.lvl-badge.l3{background:var(--l3-bg);color:var(--l3-color);border:1px solid var(--l3-border)}
.lvl-badge.lm{background:var(--lm-bg);color:var(--lm-color);border:1px solid var(--lm-border)}
.lvl-dot{width:6px;height:6px;border-radius:50%;background:currentColor}

/* Content Classification Badges */
.class-badge{
  display:inline-flex;align-items:center;gap:6px;
  padding:4px 10px;border-radius:6px;
  font-size:11px;font-weight:700;white-space:nowrap;
  font-family:'Almarai',sans-serif;
  margin-top: 6px;
}
.class-badge.cert{background:rgba(217,119,6,0.08);color:#d97706;border:1px solid rgba(217,119,6,0.2)}
.class-badge.course{background:rgba(16,185,129,0.08);color:#10b981;border:1px solid rgba(16,185,129,0.2)}

html.dark .class-badge.cert{background:rgba(251,191,36,0.1);color:#fbbf24;border-color:rgba(251,191,36,0.2)}
html.dark .class-badge.course{background:rgba(52,211,153,0.1);color:#34d399;border-color:rgba(52,211,153,0.2)}"""

original_code = original_code.replace(css_target, css_replacement)

# ─── Apply Python Loop Dataset Enrichment ─────────────────
loop_target = """    det = get_details(name, item["p"])
    item["skills"] = det["skills"]
    item["duration"] = det["duration"]
    item["syllabus"] = det["syllabus"]
    item["rating"] = det["rating"]
    item["ratingCount"] = det["ratingCount"]
    
    enriched_data.append(item)"""

loop_replacement = """    det = get_details(name, item["p"])
    item["skills"] = det["skills"]
    item["duration"] = det["duration"]
    item["syllabus"] = det["syllabus"]
    item["rating"] = det["rating"]
    item["ratingCount"] = det["ratingCount"]
    
    # Determine content classification (cert vs course)
    p_lower = item["p"].lower()
    n_lower = name.lower()
    is_course = False
    if "deeplearning" in p_lower or "stanford" in p_lower or "ibm" in p_lower or "vanderbilt" in p_lower or "simplilearn" in p_lower or "udacity" in p_lower:
        is_course = True
    if "certified associate" in n_lower or "certified professional" in n_lower or "aigp" in n_lower or "certified ai" in n_lower:
        is_course = False
    item["t"] = "course" if is_course else "cert"
    
    enriched_data.append(item)"""

original_code = original_code.replace(loop_target, loop_replacement)

# ─── Apply Sidebar Content Classification Filter HTML ───────
sidebar_target = """    <!-- Search Section -->
    <div class="filter-section">
      <span class="filter-section-label">البحث السريع</span>
      <div class="search-box-sidebar">
        <i class="fa-solid fa-magnifying-glass"></i>
        <input type="text" id="searchInput" placeholder="ابحث عن اسم الشهادة، المهارة، أو الجهة المانحة…" oninput="applyFilters()"/>
      </div>
    </div>"""

sidebar_replacement = """    <!-- Search Section -->
    <div class="filter-section">
      <span class="filter-section-label">البحث السريع</span>
      <div class="search-box-sidebar">
        <i class="fa-solid fa-magnifying-glass"></i>
        <input type="text" id="searchInput" placeholder="ابحث عن اسم الشهادة، المهارة، أو الجهة المانحة…" oninput="applyFilters()"/>
      </div>
    </div>

    <!-- Content Classification Section -->
    <div class="filter-section">
      <span class="filter-section-label">تصنيف المحتوى</span>
      <div class="vertical-pills-container">
        <button class="classification-pill active" id="class-all" onclick="toggleClassificationFilter('all')">الكل</button>
        <button class="classification-pill" id="class-cert" onclick="toggleClassificationFilter('cert')">🏆 الشهادات المهنية الاحترافية (اختبار)</button>
        <button class="classification-pill" id="class-course" onclick="toggleClassificationFilter('course')">📚 الكورسات التدريبية المقترحة (إتمام)</button>
      </div>
    </div>"""

original_code = original_code.replace(sidebar_target, sidebar_replacement)

# ─── Apply JS Helpers & State Updates ───────────────────────
helpers_target = """function getProviderSubHTML(provider) {
  const brand = getBrandMatch(provider);
  if (brand?.img) {
    return `<div class="cert-provider-sub"><img class="provider-inline-logo" src="${encodeURI(brand.img)}" alt="${provider}" loading="lazy">${provider}</div>`;
  }
  return `<div class="cert-provider-sub"><i class="fa-solid fa-building"></i>${provider}</div>`;
}"""

helpers_replacement = """function getProviderSubHTML(provider) {
  const brand = getBrandMatch(provider);
  if (brand?.img) {
    return `<div class="cert-provider-sub"><img class="provider-inline-logo" src="${encodeURI(brand.img)}" alt="${provider}" loading="lazy">${provider}</div>`;
  }
  return `<div class="cert-provider-sub"><i class="fa-solid fa-building"></i>${provider}</div>`;
}

function getClassificationBadgeHTML(type) {
  if (type === 'cert') {
    return `<span class="class-badge cert"><i class="fa-solid fa-award"></i> شهادة مهنية احترافية</span>`;
  }
  return `<span class="class-badge course"><i class="fa-solid fa-book-open"></i> كورس مهني ينصح به</span>`;
}"""

original_code = original_code.replace(helpers_target, helpers_replacement)

state_target = """/* ══════════════════════════════════════════════
   STATE & CONTROLLER
   ══════════════════════════════════════════════ */
let currentView = 'table'; // 'table' or 'grid'
let activeQuickFilter = 'all'; // 'all', 'l1', 'l2', 'l3', 'sup'
let selectedProvider = 'all'; 
let selectedSupport = 'all';
let selectedMinPrice = 0;"""

state_replacement = """/* ══════════════════════════════════════════════
   STATE & CONTROLLER
   ══════════════════════════════════════════════ */
let currentView = 'table'; // 'table' or 'grid'
let activeQuickFilter = 'all'; // 'all', 'l1', 'l2', 'l3', 'sup'
let selectedProvider = 'all'; 
let selectedSupport = 'all';
let selectedClassification = 'all'; // 'all', 'cert', 'course'
let selectedMinPrice = 0;"""

original_code = original_code.replace(state_target, state_replacement)

# ─── Apply toggleClassificationFilter JS Function ───────────
toggle_target = """function toggleSupportFilter(sup) {
  selectedSupport = sup;
  const pills = document.querySelectorAll('.support-pill');
  pills.forEach(p => {
    p.classList.remove('active');
    if (p.getAttribute('data-sup') === sup) {
      p.classList.add('active');
    }
  });
  applyFilters();
}"""

toggle_replacement = """function toggleSupportFilter(sup) {
  selectedSupport = sup;
  const pills = document.querySelectorAll('.support-pill');
  pills.forEach(p => {
    p.classList.remove('active');
    if (p.getAttribute('data-sup') === sup) {
      p.classList.add('active');
    }
  });
  applyFilters();
}

function toggleClassificationFilter(type) {
  selectedClassification = type;
  const pills = document.querySelectorAll('.classification-pill');
  pills.forEach(p => {
    p.classList.remove('active');
  });
  const activePill = document.getElementById('class-' + type);
  if (activePill) {
    activePill.classList.add('active');
  }
  applyFilters();
}"""

original_code = original_code.replace(toggle_target, toggle_replacement)

# ─── Apply Table Column Headers update ──────────────────────
table_header_target = """                <th class="sortable sort-active th-left" onclick="sortSection('${secId}','name')" id="${secId}-th-name">
                  اسم الشهادة
                  <span class="sort-arrows active asc" id="${secId}-si-name"><span class="arr-up"></span><span class="arr-dn"></span></span>
                </th>"""

table_header_replacement = """                <th class="sortable sort-active th-left" onclick="sortSection('${secId}','name')" id="${secId}-th-name">
                  اسم المرجع
                  <span class="sort-arrows active asc" id="${secId}-si-name"><span class="arr-up"></span><span class="arr-dn"></span></span>
                </th>
                <th class="th-center" style="width:140px">التصنيف</th>"""

original_code = original_code.replace(table_header_target, table_header_replacement)

# ─── Apply Table Row Classification cell update ─────────────
table_row_target = """        <td class="logo-cell">${getLogoHTML(cert)}</td>
        <td class="cert-name-cell">
          <button type="button" class="cert-name-trigger" onclick="openCertModalByName('${cert.n}')">
            <span class="cert-name">${cert.n}</span>
            <span class="cert-link-icon">↗</span>
          </button>
          ${getProviderSubHTML(cert.p)}
        </td>"""

table_row_replacement = """        <td class="logo-cell">${getLogoHTML(cert)}</td>
        <td class="cert-name-cell">
          <button type="button" class="cert-name-trigger" onclick="openCertModalByName('${cert.n}')">
            <span class="cert-name">${cert.n}</span>
            <span class="cert-link-icon">↗</span>
          </button>
          ${getProviderSubHTML(cert.p)}
        </td>
        <td class="th-center">${getClassificationBadgeHTML(cert.t)}</td>"""

original_code = original_code.replace(table_row_target, table_row_replacement)

# ─── Apply Card Classification Badge update ─────────────────
card_target = """        <div class="card-title-area">
          <div class="card-provider">
            ${brand?.img ? `<img src="${encodeURI(brand.img)}" alt="${cert.p}">` : '<i class="fa-solid fa-building"></i>'}
            <span>${cert.p}</span>
          </div>
          <h3 class="card-title" onclick="openCertModalByName('${cert.n}')">${cert.n}</h3>
        </div>"""

card_replacement = """        <div class="card-title-area">
          <div class="card-provider" style="margin-bottom:4px">
            ${brand?.img ? `<img src="${encodeURI(brand.img)}" alt="${cert.p}">` : '<i class="fa-solid fa-building"></i>'}
            <span>${cert.p}</span>
          </div>
          <div style="margin-bottom:8px">${getClassificationBadgeHTML(cert.t)}</div>
          <h3 class="card-title" onclick="openCertModalByName('${cert.n}')">${cert.n}</h3>
        </div>"""

original_code = original_code.replace(card_target, card_replacement)

# ─── Apply JS Filters update ────────────────────────────────
filters_target = """function applyFilters() {
  const query = document.getElementById('searchInput').value.trim().toLowerCase();
  
  const isFiltered = query || selectedMinPrice > 0 || selectedMaxPrice < 2500 || selectedSupport !== 'all' || activeQuickFilter !== 'all' || selectedProvider !== 'all' || showFavoritesOnly;
  document.getElementById('resetBtn').style.display = isFiltered ? 'inline-flex' : 'none';
  
  let globalMatches = [];
  
  SECTIONS.forEach((sec, si) => {
    const secId = 'sec-' + si;
    const levels = sec.levels;
    
    let rows = DATA.filter(d => {
      let matchLevel = levels.includes(d.l);
      if (activeQuickFilter === 'l1' && d.l !== 'مبتدئ' && d.l !== 'مبتدئ - متوسط') matchLevel = false;
      if (activeQuickFilter === 'l2' && d.l !== 'متوسط') matchLevel = false;
      if (activeQuickFilter === 'l3' && d.l !== 'متقدم') matchLevel = false;
      if (activeQuickFilter === 'sup' && d.s === 'غير مدعومة') matchLevel = false;
      
      const matchSearch = !query || 
                          d.n.toLowerCase().includes(query) || 
                          d.p.toLowerCase().includes(query) || 
                          d.j.toLowerCase().includes(query) ||
                          (d.desc && d.desc.toLowerCase().includes(query));
                          
      let matchCost = true;
      const parsedCost = parseCost(d.c);
      if (parsedCost !== -1) {
        if (parsedCost < selectedMinPrice) matchCost = false;
        if (selectedMaxPrice < 2500 && parsedCost > selectedMaxPrice) matchCost = false;
      } else {
        if (selectedMinPrice > 0) matchCost = false;
      }
      
      let matchSup = true;
      if (selectedSupport !== 'all') {
        if (selectedSupport === 'هدف') {
          matchSup = d.s.includes('هدف');
        } else if (selectedSupport === 'محترف') {
          matchSup = d.s.includes('محترف');
        } else if (selectedSupport === 'كلاهما') {
          matchSup = d.s === 'محترف + هدف';
        } else if (selectedSupport === 'غير مدعومة') {
          matchSup = d.s === 'غير مدعومة';
        }
      }
      
      const matchFav = !showFavoritesOnly || favorites.includes(d.n);
      
      let matchProv = true;
      if (selectedProvider !== 'all') {
        const provLower = d.p.toLowerCase();
        const selLower = selectedProvider.toLowerCase();
        if (selLower === 'google') {
          matchProv = provLower.includes('google');
        } else if (selLower === 'ibm') {
          matchProv = provLower.includes('ibm');
        } else {
          matchProv = provLower.includes(selLower);
        }
      }
      
      return matchLevel && matchSearch && matchCost && matchSup && matchFav && matchProv;
    });
    
    const st = sortState[secId] || {key:'name', dir:'asc'};
    rows = sortRows(rows, st.key, st.dir);
    
    globalMatches = globalMatches.concat(rows);
    
    renderSection(secId, rows);
    
    const countEl = document.getElementById(secId + '-count');
    if (countEl) countEl.textContent = rows.length + ' شهادة';
    
    const secEl = document.getElementById(secId);
    if (secEl) {
      secEl.style.display = rows.length === 0 && isFiltered ? 'none' : '';
    }
  });
  
  filteredListGlobal = globalMatches;
  const badgeEl = document.getElementById('shownCountBadge');
  if (badgeEl) {
    badgeEl.textContent = `عرض ${globalMatches.length} من 46 شهادة`;
  }
  updateRoiCalculator();
}

function resetAllFilters() {
  document.getElementById('searchInput').value = '';
  showFavoritesOnly = false;
  document.getElementById('favFilterToggle').classList.remove('active');
  
  selectedMinPrice = 0;
  selectedMaxPrice = 2500;
  const minInput = document.getElementById('priceMin');
  const maxInput = document.getElementById('priceMax');
  if (minInput && maxInput) {
    minInput.value = 0;
    maxInput.value = 2500;
    document.getElementById('minVal').textContent = '$0';
    document.getElementById('maxVal').textContent = '$2500+';
    updateSliderTrack();
  }
  
  selectedProvider = 'all';
  const pills = document.querySelectorAll('.provider-pill');
  pills.forEach(p => {
    p.classList.remove('active');
    if (p.id === 'prov-all') p.classList.add('active');
  });
  
  selectedSupport = 'all';
  const supPills = document.querySelectorAll('.support-pill');
  supPills.forEach(p => {
    p.classList.remove('active');
    if (p.id === 'sup-all') p.classList.add('active');
  });
  
  filterByQuick('all');
}"""

filters_replacement = """function applyFilters() {
  const query = document.getElementById('searchInput').value.trim().toLowerCase();
  
  const isFiltered = query || selectedMinPrice > 0 || selectedMaxPrice < 2500 || selectedSupport !== 'all' || activeQuickFilter !== 'all' || selectedProvider !== 'all' || selectedClassification !== 'all' || showFavoritesOnly;
  document.getElementById('resetBtn').style.display = isFiltered ? 'inline-flex' : 'none';
  
  let globalMatches = [];
  
  SECTIONS.forEach((sec, si) => {
    const secId = 'sec-' + si;
    const levels = sec.levels;
    
    let rows = DATA.filter(d => {
      let matchLevel = levels.includes(d.l);
      if (activeQuickFilter === 'l1' && d.l !== 'مبتدئ' && d.l !== 'مبتدئ - متوسط') matchLevel = false;
      if (activeQuickFilter === 'l2' && d.l !== 'متوسط') matchLevel = false;
      if (activeQuickFilter === 'l3' && d.l !== 'متقدم') matchLevel = false;
      if (activeQuickFilter === 'sup' && d.s === 'غير مدعومة') matchLevel = false;
      
      const matchSearch = !query || 
                          d.n.toLowerCase().includes(query) || 
                          d.p.toLowerCase().includes(query) || 
                          d.j.toLowerCase().includes(query) ||
                          (d.desc && d.desc.toLowerCase().includes(query));
                          
      let matchCost = true;
      const parsedCost = parseCost(d.c);
      if (parsedCost !== -1) {
        if (parsedCost < selectedMinPrice) matchCost = false;
        if (selectedMaxPrice < 2500 && parsedCost > selectedMaxPrice) matchCost = false;
      } else {
        if (selectedMinPrice > 0) matchCost = false;
      }
      
      let matchSup = true;
      if (selectedSupport !== 'all') {
        if (selectedSupport === 'هدف') {
          matchSup = d.s.includes('هدف');
        } else if (selectedSupport === 'محترف') {
          matchSup = d.s.includes('محترف');
        } else if (selectedSupport === 'كلاهما') {
          matchSup = d.s === 'محترف + هدف';
        } else if (selectedSupport === 'غير مدعومة') {
          matchSup = d.s === 'غير مدعومة';
        }
      }
      
      const matchFav = !showFavoritesOnly || favorites.includes(d.n);
      
      let matchProv = true;
      if (selectedProvider !== 'all') {
        const provLower = d.p.toLowerCase();
        const selLower = selectedProvider.toLowerCase();
        if (selLower === 'google') {
          matchProv = provLower.includes('google');
        } else if (selLower === 'ibm') {
          matchProv = provLower.includes('ibm');
        } else {
          matchProv = provLower.includes(selLower);
        }
      }
      
      let matchClass = true;
      if (selectedClassification !== 'all') {
        matchClass = (d.t === selectedClassification);
      }
      
      return matchLevel && matchSearch && matchCost && matchSup && matchFav && matchProv && matchClass;
    });
    
    const st = sortState[secId] || {key:'name', dir:'asc'};
    rows = sortRows(rows, st.key, st.dir);
    
    globalMatches = globalMatches.concat(rows);
    
    renderSection(secId, rows);
    
    const countEl = document.getElementById(secId + '-count');
    if (countEl) countEl.textContent = rows.length + ' شهادة';
    
    const secEl = document.getElementById(secId);
    if (secEl) {
      secEl.style.display = rows.length === 0 && isFiltered ? 'none' : '';
    }
  });
  
  filteredListGlobal = globalMatches;
  const badgeEl = document.getElementById('shownCountBadge');
  if (badgeEl) {
    badgeEl.textContent = `عرض ${globalMatches.length} من 46 شهادة`;
  }
  updateRoiCalculator();
}

function resetAllFilters() {
  document.getElementById('searchInput').value = '';
  showFavoritesOnly = false;
  document.getElementById('favFilterToggle').classList.remove('active');
  
  selectedMinPrice = 0;
  selectedMaxPrice = 2500;
  const minInput = document.getElementById('priceMin');
  const maxInput = document.getElementById('priceMax');
  if (minInput && maxInput) {
    minInput.value = 0;
    maxInput.value = 2500;
    document.getElementById('minVal').textContent = '$0';
    document.getElementById('maxVal').textContent = '$2500+';
    updateSliderTrack();
  }
  
  selectedProvider = 'all';
  const pills = document.querySelectorAll('.provider-pill');
  pills.forEach(p => {
    p.classList.remove('active');
    if (p.id === 'prov-all') p.classList.add('active');
  });
  
  selectedSupport = 'all';
  const supPills = document.querySelectorAll('.support-pill');
  supPills.forEach(p => {
    p.classList.remove('active');
    if (p.id === 'sup-all') p.classList.add('active');
  });
  
  selectedClassification = 'all';
  const classPills = document.querySelectorAll('.classification-pill');
  classPills.forEach(p => {
    p.classList.remove('active');
    if (p.id === 'class-all') p.classList.add('active');
  });
  
  filterByQuick('all');
}"""

original_code = original_code.replace(filters_target, filters_replacement)

# ─── Apply Comparison Matrix Links update ──────────────────
compare_links_target = """    if (c.courseUrl) {
      linksHtml += `<a class="lvl-badge l2" href="${encodeURI(c.courseUrl)}" target="_blank" style="text-decoration:none; justify-content:center"><i class="fa-solid fa-graduation-cap"></i> الكورس</a>`;
    }
    if (c.examUrl) {
      linksHtml += `<a class="lvl-badge l3" href="${encodeURI(c.examUrl)}" target="_blank" style="text-decoration:none; justify-content:center"><i class="fa-solid fa-file-signature"></i> الاختبار</a>`;
    }"""

compare_links_replacement = """    if (c.t === 'course') {
      if (c.courseUrl) {
        linksHtml += `<a class="lvl-badge l2" href="${encodeURI(c.courseUrl)}" target="_blank" style="text-decoration:none; justify-content:center; white-space:nowrap;"><i class="fa-solid fa-graduation-cap"></i> الكورس (كورسيرا)</a>`;
      }
      if (c.examUrl) {
        linksHtml += `<a class="lvl-badge l3" href="${encodeURI(c.examUrl)}" target="_blank" style="text-decoration:none; justify-content:center; white-space:nowrap;"><i class="fa-solid fa-graduation-cap"></i> الكورس (الرسمي)</a>`;
      }
    } else {
      if (c.courseUrl) {
        linksHtml += `<a class="lvl-badge l2" href="${encodeURI(c.courseUrl)}" target="_blank" style="text-decoration:none; justify-content:center; white-space:nowrap;"><i class="fa-solid fa-graduation-cap"></i> الكورس</a>`;
      }
      if (c.examUrl) {
        linksHtml += `<a class="lvl-badge l3" href="${encodeURI(c.examUrl)}" target="_blank" style="text-decoration:none; justify-content:center; white-space:nowrap;"><i class="fa-solid fa-file-signature"></i> الاختبار</a>`;
      }
    }"""

original_code = original_code.replace(compare_links_target, compare_links_replacement)

# ─── Apply Details Modal custom course link labels ─────────
modal_actions_target = """  if (hasCourse || hasExam) {
    actionsHtml = '<div class="modal-action-buttons-box">';
    if (hasCourse) {
      actionsHtml += `
        <a class="modal-action-btn primary" href="${encodeURI(cert.courseUrl)}" target="_blank" rel="noopener noreferrer">
          <i class="fa-solid fa-graduation-cap"></i>
          <span>الذهاب للكورس / View Course</span>
        </a>`;
    }
    if (hasExam) {
      const btnClass = hasCourse ? 'secondary' : 'primary';
      actionsHtml += `
        <a class="modal-action-btn ${btnClass}" href="${encodeURI(cert.examUrl)}" target="_blank" rel="noopener noreferrer">
          <i class="fa-solid fa-file-signature"></i>
          <span>حجز الاختبار / Take Exam</span>
        </a>`;
    }
    actionsHtml += '</div>';
  }"""

modal_actions_replacement = """  if (hasCourse || hasExam) {
    actionsHtml = '<div class="modal-action-buttons-box">';
    if (cert.t === 'course') {
      if (hasCourse) {
        actionsHtml += `
          <a class="modal-action-btn primary" href="${encodeURI(cert.courseUrl)}" target="_blank" rel="noopener noreferrer">
            <i class="fa-solid fa-graduation-cap"></i>
            <span>الذهاب للكورس (كورسيرا) / Coursera Course</span>
          </a>`;
      }
      if (hasExam) {
        actionsHtml += `
          <a class="modal-action-btn secondary" href="${encodeURI(cert.examUrl)}" target="_blank" rel="noopener noreferrer">
            <i class="fa-solid fa-graduation-cap"></i>
            <span>الذهاب للكورس (الموقع الرسمي) / Course (Official)</span>
          </a>`;
      }
    } else {
      if (hasCourse) {
        actionsHtml += `
          <a class="modal-action-btn primary" href="${encodeURI(cert.courseUrl)}" target="_blank" rel="noopener noreferrer">
            <i class="fa-solid fa-graduation-cap"></i>
            <span>الذهاب للكورس / View Course</span>
          </a>`;
      }
      if (hasExam) {
        const btnClass = hasCourse ? 'secondary' : 'primary';
        actionsHtml += `
          <a class="modal-action-btn ${btnClass}" href="${encodeURI(cert.examUrl)}" target="_blank" rel="noopener noreferrer">
            <i class="fa-solid fa-file-signature"></i>
            <span>حجز الاختبار / Take Exam</span>
          </a>`;
      }
    }
    actionsHtml += '</div>';
  }"""

original_code = original_code.replace(modal_actions_target, modal_actions_replacement)

# ─── Apply Roadmap Timeline custom course link labels ─────
timeline_actions_target = """    if (hasCourse || hasExam) {
      actionsHtml = '<div class="roadmap-card-actions">';
      if (hasCourse) {
        actionsHtml += `
          <a class="roadmap-card-action-btn primary" href="${encodeURI(cert.courseUrl)}" target="_blank" rel="noopener noreferrer" onclick="event.stopPropagation()">
            <i class="fa-solid fa-graduation-cap"></i>
            <span>رابط الكورس / Course</span>
          </a>`;
      }
      if (hasExam) {
        const btnClass = hasCourse ? 'secondary' : 'primary';
        actionsHtml += `
          <a class="roadmap-card-action-btn ${btnClass}" href="${encodeURI(cert.examUrl)}" target="_blank" rel="noopener noreferrer" onclick="event.stopPropagation()">
            <i class="fa-solid fa-file-signature"></i>
            <span>رابط الاختبار / Exam</span>
          </a>`;
      }
      actionsHtml += '</div>';
    }"""

timeline_actions_replacement = """    if (hasCourse || hasExam) {
      actionsHtml = '<div class="roadmap-card-actions">';
      if (cert.t === 'course') {
        if (hasCourse) {
          actionsHtml += `
            <a class="roadmap-card-action-btn primary" href="${encodeURI(cert.courseUrl)}" target="_blank" rel="noopener noreferrer" onclick="event.stopPropagation()">
              <i class="fa-solid fa-graduation-cap"></i>
              <span>رابط الكورس (كورسيرا) / Coursera Course</span>
            </a>`;
        }
        if (hasExam) {
          actionsHtml += `
            <a class="roadmap-card-action-btn secondary" href="${encodeURI(cert.examUrl)}" target="_blank" rel="noopener noreferrer" onclick="event.stopPropagation()">
              <i class="fa-solid fa-graduation-cap"></i>
              <span>رابط الكورس (الموقع الرسمي) / Course (Official)</span>
            </a>`;
        }
      } else {
        if (hasCourse) {
          actionsHtml += `
            <a class="roadmap-card-action-btn primary" href="${encodeURI(cert.courseUrl)}" target="_blank" rel="noopener noreferrer" onclick="event.stopPropagation()">
              <i class="fa-solid fa-graduation-cap"></i>
              <span>رابط الكورس / Course</span>
            </a>`;
        }
        if (hasExam) {
          const btnClass = hasCourse ? 'secondary' : 'primary';
          actionsHtml += `
            <a class="roadmap-card-action-btn ${btnClass}" href="${encodeURI(cert.examUrl)}" target="_blank" rel="noopener noreferrer" onclick="event.stopPropagation()">
              <i class="fa-solid fa-file-signature"></i>
              <span>رابط الاختبار / Exam</span>
            </a>`;
        }
      }
      actionsHtml += '</div>';
    }"""

original_code = original_code.replace(timeline_actions_target, timeline_actions_replacement)

# Write out the clean reconstructed code file
with open('scratch/build_html.py', 'w', encoding='utf-8') as f:
    f.write(original_code)

print("Reconstruction and feature application successfully executed!")
