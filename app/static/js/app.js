document.addEventListener('DOMContentLoaded', () => {
    
    const searchInput = document.getElementById('searchInput');
    
    if (searchInput) {
        searchInput.addEventListener('keyup', function() {
            const filter = this.value.toUpperCase();
            const rows = document.querySelectorAll('#ratesTable tbody tr');

            rows.forEach(row => {
                const code = row.cells[0].textContent.toUpperCase();
                const name = row.cells[1].textContent.toUpperCase();
                
                if (code.includes(filter) || name.includes(filter)) {
                    row.style.display = '';
                } else {
                    row.style.display = 'none';
                }
            });
        });
    }

    const headers = document.querySelectorAll('#ratesTable th');
    let currentSort = { column: -1, direction: 'asc' };

    headers.forEach((header, index) => {
        header.addEventListener('click', () => {
            const dataType = header.getAttribute('data-type');
            sortTableByColumn(index, dataType, headers);
        });
    });

    function sortTableByColumn(columnIndex, dataType, allHeaders) {
        const table = document.getElementById('ratesTable');
        const tbody = table.querySelector('tbody');
        const rows = Array.from(tbody.querySelectorAll('tr'));

        const direction = (currentSort.column === columnIndex && currentSort.direction === 'asc') ? 'desc' : 'asc';
        currentSort = { column: columnIndex, direction: direction };

        allHeaders.forEach(h => h.querySelector('span').textContent = '↕');
        allHeaders[columnIndex].querySelector('span').textContent = direction === 'asc' ? '↓' : '↑';

        const sortedRows = rows.sort((a, b) => {
            const aText = a.cells[columnIndex].textContent.trim();
            const bText = b.cells[columnIndex].textContent.trim();

            if (dataType === 'number') {
                const aNum = parseFloat(aText) || 0;
                const bNum = parseFloat(bText) || 0;
                return direction === 'asc' ? aNum - bNum : bNum - aNum;
            } else {
                return direction === 'asc' ? aText.localeCompare(bText) : bText.localeCompare(aText);
            }
        });

        tbody.append(...sortedRows);
    }
});