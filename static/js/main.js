document.addEventListener('DOMContentLoaded', function() {
    document.querySelectorAll('.clickable-row').forEach(row => {
        row.addEventListener('click', function() {
            window.location.href = this.dataset.href;
        });
    });

    const searchInput = document.getElementById('search-input');
    const searchResults = document.getElementById('search-results');
    
    if (searchInput && searchResults) {
        let timeout;
        
        searchInput.addEventListener('input', function() {
            const query = this.value.trim();
            
            clearTimeout(timeout);
            
            if (!query) {
                searchResults.innerHTML = '';
                searchResults.style.display = 'none';
                return;
            }
            
            timeout = setTimeout(() => {
                fetch(`/search?q=${encodeURIComponent(query)}`)
                    .then(response => response.json())
                    .then(results => {
                        if (results.length > 0) {
                            searchResults.innerHTML = results.map(team => `
                                <a href="/detail/${team.id}">
                                    <img src="${team.crest}" alt="${team.name}">
                                    <span>${team.name} (${team.english_name})</span>
                                </a>
                            `).join('');
                            searchResults.style.display = 'block';
                        } else {
                            searchResults.innerHTML = '<a class="dropdown-item text-muted">未找到球队</a>';
                            searchResults.style.display = 'block';
                        }
                    })
                    .catch(error => {
                        console.error('搜索失败:', error);
                    });
            }, 300);
        });
        
        document.addEventListener('click', function(e) {
            if (!searchInput.contains(e.target) && !searchResults.contains(e.target)) {
                searchResults.style.display = 'none';
            }
        });
    }
});