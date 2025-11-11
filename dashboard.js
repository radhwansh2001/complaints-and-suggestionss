document.addEventListener('DOMContentLoaded', function () {
    const tableBody = document.getElementById('requests-table-body');
    const filterType = document.getElementById('filter-type');

    function renderTable(requests, filter) {
        tableBody.innerHTML = '';
        requests.filter(r => filter === 'all' || r.type === filter)
            .forEach(r => {
                const tr = document.createElement('tr');
                tr.innerHTML = `
                    <td>${r.id}</td>
                    <td>${r.type}</td>
                    <td>${r.name}</td>
                    <td>${r.college}</td>
                    <td>${r.department}</td>
                    <td>${r.role}</td>
                    <td>${r.email}</td>
                    <td>${r.message}</td>
                    <td>${r.image ? `<img src="${r.image}" alt="صورة">` : '-'}</td>
                    <td>${r.video ? `<video src="${r.video}" controls></video>` : '-'}</td>
                    <td>${r.created_at}</td>
                    <td>
                        <button class="action-btn">حذف</button>
                    </td>
                `;
                tableBody.appendChild(tr);
            });
    }

    let requestsData = [];
    function fetchRequests() {
        fetch('/api/requests')
            .then(res => res.json())
            .then(data => {
                requestsData = data;
                renderTable(requestsData, filterType.value);
            });
    }

    filterType.addEventListener('change', function () {
        renderTable(requestsData, this.value);
    });

    fetchRequests();
});