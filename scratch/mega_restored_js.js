 should remove the line number, colon, and leading space.
2670:     document.documentElement.classList.add('light');
2671:     localStorage.setItem('theme', 'light');
2672:   } else {
2673:     document.documentElement.classList.add('dark');
2674:     document.documentElement.classList.remove('light');
2675:     localStorage.setItem('theme', 'dark');
2676:   }
2677:   updateThemeToggleButton();
2678: }
2679: 
2680: function toggleMobileSidebar() {
2681:   const sidebar = document.getElementById('sidebarFilters');
2682:   const backdrop = document.getElementById('sidebarBackdrop');
2683:   if (sidebar && backdrop) {
2684:     sidebar.classList.toggle('show');
2685:     backdrop.classList.toggle('show');
2686:   }
2687: }
2688: 
2689: function changeView(mode) {
2690:   currentView = mode;
2691:   const tblBtn = document.getElementById('btn-view-table');
2692:   const grdBtn = document.getElementById('btn-view-grid');
2693:   if (tblBtn) tblBtn.classList.toggle('active', mode === 'table');
2694:   if (grdBtn) grdBtn.classList.toggle('active', mode === 'grid');
2695:   
2696:   const main = document.getElementById('mainContent');
2697:   if (main) main.className = 'main view-' + mode;
2698:   
2699:   applyFilters();
2700: }
2701: 
2702: /* Bookmarking Logic */
2703: function toggleFavorite(name, event) {
2704:   if (event) event.stopPropagation();
2705:   const idx = favorites.indexOf(name);
2706:   if (idx > -1) {
2707:     favorites.splice(idx, 1);
2708:   } else {
2709:     favorites.push(name);
2710:   }
2711:   localStorage.setItem('cert_bookmarks', JSON.stringify(favorites));
2712:   applyFilters();
2713: }
2714: 
2715: function toggleFavFilter() {
2716:   showFavoritesOnly = !showFavoritesOnly;
2717:   document.getElementById('favFilterToggle').classList.toggle('active', showFavoritesOnly);
2718:   applyFilters();
2719: }
2720: 
2721: /* Quick Stats Filter click */
2722: function filterByQuick(stat) {
2723:   ['all', 'l1', 'l2', 'l3', 'supported'].forEach(s => {
2724:     document.getElementById('stat-' + s).classList.remove('active-stat');
2725:   });
2726:   
2727:   activeQuickFilter = stat;
2728:   const targetId = stat === 'sup' ? 'stat-supported' : 'stat-' + stat;
2729:   document.getElementById(targetId).classList.add('active-stat');
2730:   
2731:   applyFilters();
2732: }
2733: 
2734: function toggleProviderFilter(prov) {
2735:   selectedProvider = prov;
2736:   const pills = document.querySelectorAll('.provider-pill');
2737:   pills.forEach(p => {
2738:     p.classList.remove('active');
2739:     if (p.getAttribute('data-prov') === prov) {
2740:       p.classList.add('active');
2741:     }
2742:   });
2743:   applyFilters();
2744: }
2745: 
2746: function toggleSupportFilter(sup) {
2747:   selectedSupport = sup;
2748:   const pills = document.querySelectorAll('.support-pill');
2749:   pills.forEach(p => {
2750:     p.classList.remove('active');
The above content does NOT show the entire file contents. If you need to view any lines of the file which were not shown to complete your task, call this tool again to view those lines.
