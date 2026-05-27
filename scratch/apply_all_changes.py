import os
import re

html_path = r"c:\Users\salam\OneDrive\سطح المكتب\Git_Hub_Repos\AI Professional Certificates\شهادات_الذكاء_الاصطناعي (1).html"

with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Update isFiltered in applyFilters
is_filtered_old = "const isFiltered = query || selectedMinPrice > 0 || selectedMaxPrice < 2500 || selectedSupport !== 'all' || activeQuickFilter !== 'all' || selectedProvider !== 'all' || showFavoritesOnly;"
is_filtered_new = "const isFiltered = query || selectedMinPrice > 0 || selectedMaxPrice < 2500 || selectedSupport !== 'all' || activeQuickFilter !== 'all' || selectedProvider !== 'all' || selectedClassification !== 'all' || showFavoritesOnly;"

if is_filtered_old in content:
    content = content.replace(is_filtered_old, is_filtered_new)
    print("Updated isFiltered in applyFilters successfully.")
else:
    print("isFiltered not found or already updated.")

# 2. Update match filtering inside applyFilters
filter_old_block = """      const matchFav = !showFavoritesOnly || favorites.includes(d.n);
      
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
      
      return matchLevel && matchSearch && matchCost && matchSup && matchFav && matchProv;"""

filter_new_block = """      const matchFav = !showFavoritesOnly || favorites.includes(d.n);
      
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
      
      return matchLevel && matchSearch && matchCost && matchSup && matchFav && matchProv && matchClass;"""

if filter_old_block in content:
    content = content.replace(filter_old_block, filter_new_block)
    print("Updated filter match conditions inside applyFilters successfully.")
else:
    # Try with slightly different whitespaces/carriage returns
    normalized_content = content.replace("\r\n", "\n")
    normalized_old = filter_old_block.replace("\r\n", "\n")
    normalized_new = filter_new_block.replace("\r\n", "\n")
    if normalized_old in normalized_content:
        content = normalized_content.replace(normalized_old, normalized_new)
        print("Updated filter match conditions successfully after normalizing newlines.")
    else:
        print("Warning: Filter match conditions inside applyFilters not found!")

# 3. Update resetAllFilters to include classification reset
reset_old_block = """  selectedSupport = 'all';
  const supPills = document.querySelectorAll('.support-pill');
  supPills.forEach(p => {
    p.classList.remove('active');
    if (p.id === 'sup-all') p.classList.add('active');
  });
  
  filterByQuick('all');"""

reset_new_block = """  selectedSupport = 'all';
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
  
  filterByQuick('all');"""

if reset_old_block in content:
    content = content.replace(reset_old_block, reset_new_block)
    print("Updated resetAllFilters successfully.")
else:
    normalized_content = content.replace("\r\n", "\n")
    normalized_old = reset_old_block.replace("\r\n", "\n")
    normalized_new = reset_new_block.replace("\r\n", "\n")
    if normalized_old in normalized_content:
        content = normalized_content.replace(normalized_old, normalized_new)
        print("Updated resetAllFilters successfully after normalizing newlines.")
    else:
        print("Warning: resetAllFilters block not found!")

# 4. Insert all restored JS functions right after resetAllFilters() closing brace
# Let's locate "function resetAllFilters() {" and find its end brace
pos = content.find("function resetAllFilters()")
if pos != -1:
    brace_idx = content.find('{', pos)
    if brace_idx != -1:
        depth = 1
        curr = brace_idx + 1
        while depth > 0 and curr < len(content):
            if content[curr] == '{':
                depth += 1
            elif content[curr] == '}':
                depth -= 1
            curr += 1
        
        # We found the end of resetAllFilters! Let's insert the missing JS functions directly after it.
        restored_js_block = """

/* ==========================================
   RESTORED FILTER & COMPARISON SYSTEMS
   ========================================== */

/* Bookmarking Logic */
function toggleFavorite(name, event) {
  if (event) event.stopPropagation();
  const idx = favorites.indexOf(name);
  if (idx > -1) {
    favorites.splice(idx, 1);
  } else {
    favorites.push(name);
  }
  localStorage.setItem('cert_bookmarks', JSON.stringify(favorites));
  applyFilters();
}

function toggleFavFilter() {
  showFavoritesOnly = !showFavoritesOnly;
  const btn = document.getElementById('favFilterToggle');
  if (btn) btn.classList.toggle('active', showFavoritesOnly);
  applyFilters();
}

/* Quick Stats Filter click */
function filterByQuick(stat) {
  ['all', 'l1', 'l2', 'l3', 'supported'].forEach(s => {
    const el = document.getElementById('stat-' + s);
    if (el) el.classList.remove('active-stat');
  });
  
  activeQuickFilter = stat;
  const targetId = stat === 'sup' ? 'stat-supported' : 'stat-' + stat;
  const targetEl = document.getElementById(targetId);
  if (targetEl) targetEl.classList.add('active-stat');
  
  applyFilters();
}

function toggleProviderFilter(prov) {
  selectedProvider = prov;
  const pills = document.querySelectorAll('.provider-pill');
  pills.forEach(p => {
    p.classList.remove('active');
    if (p.getAttribute('data-prov') === prov || (prov === 'all' && p.id === 'prov-all')) {
      p.classList.add('active');
    }
  });
  applyFilters();
}

function toggleSupportFilter(sup) {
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
}

/* Comparison System */
let comparedCerts = [];

function toggleComparison(certName, event) {
  const cert = DATA.find(c => c.n === certName);
  if (!cert) return;
  
  const isChecked = event.target.checked;
  const idx = comparedCerts.findIndex(c => c.n === certName);
  if (isChecked && idx === -1) {
    if (comparedCerts.length >= 3) {
      showToast("يمكنك مقارنة 3 شهادات فقط", "warning");
      event.target.checked = false;
      return;
    }
    comparedCerts.push(cert);
  } else if (!isChecked && idx > -1) {
    comparedCerts.splice(idx, 1);
  }
  updateCompareDrawer();
}

function updateCompareDrawer() {
  const drawer = document.getElementById('compareDrawer');
  const countEl = document.getElementById('compareCount');
  const badgesEl = document.getElementById('compareBadges');
  
  if (!drawer || !countEl || !badgesEl) return;
  
  countEl.textContent = comparedCerts.length;
  badgesEl.innerHTML = '';
  
  comparedCerts.forEach((c, idx) => {
    const badge = document.createElement('div');
    badge.className = 'compare-badge';
    badge.innerHTML = `
      <span>${c.n}</span>
      <i class="fa-solid fa-circle-xmark" onclick="removeCompare('${c.n}')"></i>
    `;
    badgesEl.appendChild(badge);
  });
  
  drawer.classList.toggle('show', comparedCerts.length > 0);
  
  const allCheckboxes = document.querySelectorAll('.compare-checkbox');
  allCheckboxes.forEach(cb => {
    const name = cb.dataset.certName;
    cb.checked = comparedCerts.some(c => c.n === name);
  });
}

function removeCompare(name) {
  const idx = comparedCerts.findIndex(c => c.n === name);
  if (idx > -1) {
    comparedCerts.splice(idx, 1);
  }
  updateCompareDrawer();
}

function clearComparison() {
  comparedCerts = [];
  updateCompareDrawer();
}

function openComparisonModal() {
  if (comparedCerts.length === 0) return;
  const modal = document.getElementById('compareModal');
  const tableContainer = document.getElementById('compareTableContainer');
  
  if (!modal || !tableContainer) return;
  
  // Build comparison matrix
  let html = `
    <table class="compare-table">
      <thead>
        <tr>
          <th>الميزة</th>
  `;
  
  comparedCerts.forEach(c => {
    html += `<th>${c.n}</th>`;
  });
  
  html += `
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>الجهة المانحة</strong></td>
  `;
  comparedCerts.forEach(c => {
    html += `<td>${c.p}</td>`;
  });
  
  html += `
        </tr>
        <tr>
          <td><strong>المستوى</strong></td>
  `;
  comparedCerts.forEach(c => {
    html += `<td>${c.l}</td>`;
  });
  
  html += `
        </tr>
        <tr>
          <td><strong>التكلفة</strong></td>
  `;
  comparedCerts.forEach(c => {
    html += `<td>${c.c}</td>`;
  });
  
  html += `
        </tr>
        <tr>
          <td><strong>الصلاحية</strong></td>
  `;
  comparedCerts.forEach(c => {
    html += `<td>${c.v}</td>`;
  });
  
  html += `
        </tr>
        <tr>
          <td><strong>الدعم المالي</strong></td>
  `;
  comparedCerts.forEach(c => {
    html += `<td>${c.s}</td>`;
  });
  
  html += `
        </tr>
        <tr>
          <td><strong>التصنيف</strong></td>
  `;
  comparedCerts.forEach(c => {
    html += `<td>${c.t === 'course' ? 'كورس مهني ينصح به' : 'شهادة مهنية احترافية'}</td>`;
  });
  
  html += `
        </tr>
        <tr>
          <td><strong>روابط مباشرة</strong></td>
  `;
  comparedCerts.forEach(c => {
    let linksHtml = '';
    if (c.t === 'course') {
      if (c.courseUrl) {
        linksHtml += `<a class="lvl-badge l2" href="\${encodeURI(c.courseUrl)}" target="_blank" style="text-decoration:none; justify-content:center; white-space:nowrap;"><i class="fa-solid fa-graduation-cap"></i> الكورس (كورسيرا)</a>`;
      }
      if (c.examUrl) {
        linksHtml += `<a class="lvl-badge l3" href="\${encodeURI(c.examUrl)}" target="_blank" style="text-decoration:none; justify-content:center; white-space:nowrap;"><i class="fa-solid fa-graduation-cap"></i> الكورس (الرسمي)</a>`;
      }
    } else {
      if (c.courseUrl) {
        linksHtml += `<a class="lvl-badge l2" href="\${encodeURI(c.courseUrl)}" target="_blank" style="text-decoration:none; justify-content:center; white-space:nowrap;"><i class="fa-solid fa-graduation-cap"></i> الكورس</a>`;
      }
      if (c.examUrl) {
        linksHtml += `<a class="lvl-badge l3" href="\${encodeURI(c.examUrl)}" target="_blank" style="text-decoration:none; justify-content:center; white-space:nowrap;"><i class="fa-solid fa-file-signature"></i> الاختبار</a>`;
      }
    }
    html += `<td><div style="display:flex; flex-direction:column; gap:6px">\${linksHtml}</div></td>`;
  });
  
  html += `
        </tr>
      </tbody>
    </table>
  `;
  
  tableContainer.innerHTML = html;
  modal.classList.add('show');
  modal.setAttribute('aria-hidden', 'false');
}

function closeComparisonModal() {
  const modal = document.getElementById('compareModal');
  if (modal) {
    modal.classList.remove('show');
    modal.setAttribute('aria-hidden', 'true');
  }
}

function handleOutsideClickComparison(e) {
  const modal = document.getElementById('compareModal');
  if (e.target === modal) {
    closeComparisonModal();
  }
}

function updateComparisonUI() {
  updateCompareDrawer();
}

function updateSliderTrack() {
  // Dummy implementation to prevent reference errors since slider has been removed
}
"""
        new_content = content[:curr] + restored_js_block + content[curr:]
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(new_content)
        print("Successfully inserted all restored JS functions after resetAllFilters!")
    else:
        print("Brace for resetAllFilters not found.")
else:
     print("resetAllFilters function declaration not found in HTML.")

print("All transformations complete.")
