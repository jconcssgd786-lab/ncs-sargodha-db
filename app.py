<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>NCS Sargodha — Management Portal</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        .loader {
            border: 3px solid #f3f3f3;
            border-top: 3px solid #1e3a8a;
            border-radius: 50%;
            width: 20px;
            height: 20px;
            animation: spin 1s linear infinite;
            display: inline-block;
        }
        @keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
    </style>
</head>
<body class="bg-slate-100 text-slate-800 font-sans min-h-screen">

    <!-- Top Navigation -->
    <nav class="bg-blue-900 text-white shadow-md">
        <div class="max-w-7xl mx-auto px-4 py-4 flex justify-between items-center">
            <div>
                <h1 class="text-xl font-bold tracking-wide">NCS SARGODHA</h1>
                <p class="text-xs text-blue-200">Campus Management & GitHub Cloud Sync</p>
            </div>
            <div class="flex items-center gap-4">
                <span id="syncStatus" class="text-xs bg-blue-800 px-3 py-1 rounded-full">Disconnected</span>
                <button onclick="toggleModal('configModal')" class="bg-amber-500 hover:bg-amber-600 text-slate-900 font-semibold text-sm px-4 py-2 rounded transition">
                    GitHub API Setup
                </button>
            </div>
        </div>
    </nav>

    <!-- Main Container -->
    <div class="max-w-7xl mx-auto px-4 py-6">
        
        <!-- Summary Cards -->
        <div class="grid grid-cols-1 md:grid-cols-3 gap-6 mb-6">
            <div class="bg-white p-6 rounded-lg shadow border-l-4 border-blue-800">
                <p class="text-sm text-slate-500 uppercase font-semibold">Total Students</p>
                <p id="statStudents" class="text-3xl font-bold mt-1">0</p>
            </div>
            <div class="bg-white p-6 rounded-lg shadow border-l-4 border-emerald-600">
                <p class="text-sm text-slate-500 uppercase font-semibold">Total Faculty & Staff</p>
                <p id="statStaff" class="text-3xl font-bold mt-1">0</p>
            </div>
            <div class="bg-white p-6 rounded-lg shadow border-l-4 border-amber-500">
                <p class="text-sm text-slate-500 uppercase font-semibold">Fee Collected (PKR)</p>
                <p id="statFees" class="text-3xl font-bold mt-1">0</p>
            </div>
        </div>

        <!-- Tabs -->
        <div class="flex border-b border-slate-300 mb-6 gap-2">
            <button onclick="switchTab('students')" id="tab-students" class="tab-btn px-6 py-3 font-semibold text-blue-900 border-b-2 border-blue-900">Students</button>
            <button onclick="switchTab('staff')" id="tab-staff" class="tab-btn px-6 py-3 font-semibold text-slate-500 hover:text-blue-900">Faculty & Staff</button>
            <button onclick="switchTab('fees')" id="tab-fees" class="tab-btn px-6 py-3 font-semibold text-slate-500 hover:text-blue-900">Fee Ledger</button>
        </div>

        <!-- Students Section -->
        <div id="view-students" class="tab-view bg-white p-6 rounded-lg shadow">
            <div class="flex flex-col md:flex-row justify-between items-center mb-4 gap-4">
                <h2 class="text-lg font-bold">Student Directory</h2>
                <div class="flex gap-2 w-full md:w-auto">
                    <input type="text" id="searchStudent" onkeyup="renderTables()" placeholder="Search roll no or name..." class="border rounded px-3 py-2 text-sm w-full md:w-64">
                    <button onclick="toggleModal('studentModal')" class="bg-blue-900 hover:bg-blue-800 text-white text-sm px-4 py-2 rounded whitespace-nowrap">+ Add Student</button>
                </div>
            </div>
            <div class="overflow-x-auto">
                <table class="w-full text-left border-collapse">
                    <thead>
                        <tr class="bg-slate-100 border-b text-xs uppercase text-slate-600">
                            <th class="p-3">Roll No</th>
                            <th class="p-3">Full Name</th>
                            <th class="p-3">Class / Program</th>
                            <th class="p-3">Contact</th>
                            <th class="p-3 text-right">Actions</th>
                        </tr>
                    </thead>
                    <tbody id="studentTableBody" class="divide-y text-sm"></tbody>
                </table>
            </div>
        </div>

        <!-- Staff Section -->
        <div id="view-staff" class="tab-view hidden bg-white p-6 rounded-lg shadow">
            <div class="flex justify-between items-center mb-4">
                <h2 class="text-lg font-bold">Faculty & Staff Records</h2>
                <button onclick="toggleModal('staffModal')" class="bg-emerald-700 hover:bg-emerald-600 text-white text-sm px-4 py-2 rounded">+ Add Staff</button>
            </div>
            <div class="overflow-x-auto">
                <table class="w-full text-left border-collapse">
                    <thead>
                        <tr class="bg-slate-100 border-b text-xs uppercase text-slate-600">
                            <th class="p-3">Staff ID</th>
                            <th class="p-3">Name</th>
                            <th class="p-3">Designation</th>
                            <th class="p-3">Department</th>
                            <th class="p-3 text-right">Actions</th>
                        </tr>
                    </thead>
                    <tbody id="staffTableBody" class="divide-y text-sm"></tbody>
                </table>
            </div>
        </div>

        <!-- Fees Section -->
        <div id="view-fees" class="tab-view hidden bg-white p-6 rounded-lg shadow">
            <div class="flex justify-between items-center mb-4">
                <h2 class="text-lg font-bold">Fee Collection Ledger</h2>
                <button onclick="toggleModal('feeModal')" class="bg-amber-600 hover:bg-amber-500 text-white text-sm px-4 py-2 rounded">+ Record Payment</button>
            </div>
            <div class="overflow-x-auto">
                <table class="w-full text-left border-collapse">
                    <thead>
                        <tr class="bg-slate-100 border-b text-xs uppercase text-slate-600">
                            <th class="p-3">Receipt #</th>
                            <th class="p-3">Roll No</th>
                            <th class="p-3">Student Name</th>
                            <th class="p-3">Month</th>
                            <th class="p-3">Amount (PKR)</th>
                            <th class="p-3 text-right">Actions</th>
                        </tr>
                    </thead>
                    <tbody id="feeTableBody" class="divide-y text-sm"></tbody>
                </table>
            </div>
        </div>
    </div>

    <!-- GitHub Configuration Modal -->
    <div id="configModal" class="fixed inset-0 bg-black/50 hidden flex items-center justify-center p-4 z-50">
        <div class="bg-white rounded-lg max-w-md w-full p-6 shadow-xl">
            <h3 class="text-lg font-bold mb-2">GitHub Repository Configuration</h3>
            <p class="text-xs text-slate-500 mb-4">Credentials are stored locally in your browser's localStorage.</p>
            <div class="space-y-3 text-sm">
                <div>
                    <label class="block font-semibold mb-1">GitHub Username / Org</label>
                    <input type="text" id="ghOwner" placeholder="e.g., ncs-sargodha" class="w-full border rounded px-3 py-2">
                </div>
                <div>
                    <label class="block font-semibold mb-1">Repository Name</label>
                    <input type="text" id="ghRepo" placeholder="e.g., campus-db" class="w-full border rounded px-3 py-2">
                </div>
                <div>
                    <label class="block font-semibold mb-1">File Path</label>
                    <input type="text" id="ghPath" value="database.json" class="w-full border rounded px-3 py-2">
                </div>
                <div>
                    <label class="block font-semibold mb-1">Personal Access Token (PAT)</label>
                    <input type="password" id="ghToken" placeholder="ghp_xxxxxxxxxxxx" class="w-full border rounded px-3 py-2">
                </div>
            </div>
            <div class="flex justify-end gap-2 mt-6">
                <button onclick="toggleModal('configModal')" class="px-4 py-2 text-sm text-slate-600">Cancel</button>
                <button onclick="saveConfig()" class="bg-blue-900 text-white px-4 py-2 rounded text-sm font-semibold">Save & Sync</button>
            </div>
        </div>
    </div>

    <!-- Add Student Modal -->
    <div id="studentModal" class="fixed inset-0 bg-black/50 hidden flex items-center justify-center p-4 z-50">
        <div class="bg-white rounded-lg max-w-md w-full p-6">
            <h3 class="text-lg font-bold mb-4">Enroll New Student</h3>
            <form onsubmit="addStudent(event)" class="space-y-3 text-sm">
                <input type="text" id="stRoll" placeholder="Roll Number (e.g., NCS-26-101)" required class="w-full border rounded px-3 py-2">
                <input type="text" id="stName" placeholder="Student Full Name" required class="w-full border rounded px-3 py-2">
                <input type="text" id="stClass" placeholder="Class / Grade (e.g., Grade 10 - Science)" required class="w-full border rounded px-3 py-2">
                <input type="text" id="stPhone" placeholder="Guardian Contact Number" required class="w-full border rounded px-3 py-2">
                <div class="flex justify-end gap-2 pt-3">
                    <button type="button" onclick="toggleModal('studentModal')" class="px-4 py-2 text-slate-600">Cancel</button>
                    <button type="submit" class="bg-blue-900 text-white px-4 py-2 rounded font-semibold">Save to GitHub</button>
                </div>
            </form>
        </div>
    </div>

    <!-- Add Staff Modal -->
    <div id="staffModal" class="fixed inset-0 bg-black/50 hidden flex items-center justify-center p-4 z-50">
        <div class="bg-white rounded-lg max-w-md w-full p-6">
            <h3 class="text-lg font-bold mb-4">Add Faculty / Staff Member</h3>
            <form onsubmit="addStaff(event)" class="space-y-3 text-sm">
                <input type="text" id="sfId" placeholder="Staff ID (e.g., EMP-04)" required class="w-full border rounded px-3 py-2">
                <input type="text" id="sfName" placeholder="Full Name" required class="w-full border rounded px-3 py-2">
                <input type="text" id="sfRole" placeholder="Designation (e.g., Senior Lecturer)" required class="w-full border rounded px-3 py-2">
                <input type="text" id="sfDept" placeholder="Department (e.g., Mathematics)" required class="w-full border rounded px-3 py-2">
                <div class="flex justify-end gap-2 pt-3">
                    <button type="button" onclick="toggleModal('staffModal')" class="px-4 py-2 text-slate-600">Cancel</button>
                    <button type="submit" class="bg-emerald-700 text-white px-4 py-2 rounded font-semibold">Save to GitHub</button>
                </div>
            </form>
        </div>
    </div>

    <!-- Add Fee Modal -->
    <div id="feeModal" class="fixed inset-0 bg-black/50 hidden flex items-center justify-center p-4 z-50">
        <div class="bg-white rounded-lg max-w-md w-full p-6">
            <h3 class="text-lg font-bold mb-4">Record Fee Payment</h3>
            <form onsubmit="addFee(event)" class="space-y-3 text-sm">
                <input type="text" id="feRoll" placeholder="Student Roll Number" required class="w-full border rounded px-3 py-2">
                <input type="text" id="feName" placeholder="Student Name" required class="w-full border rounded px-3 py-2">
                <input type="text" id="feMonth" placeholder="Fee Month (e.g., December 2026)" required class="w-full border rounded px-3 py-2">
                <input type="number" id="feAmount" placeholder="Amount in PKR" required class="w-full border rounded px-3 py-2">
                <div class="flex justify-end gap-2 pt-3">
                    <button type="button" onclick="toggleModal('feeModal')" class="px-4 py-2 text-slate-600">Cancel</button>
                    <button type="submit" class="bg-amber-600 text-white px-4 py-2 rounded font-semibold">Record & Sync</button>
                </div>
            </form>
        </div>
    </div>

    <script>
        // Application State
        let db = { students: [], staff: [], fees: [] };
        let currentSha = null;

        // UTF-8 Safe Base64 Encoding/Decoding for GitHub API
        function encodeBase64(str) {
            return btoa(unescape(encodeURIComponent(str)));
        }
        function decodeBase64(str) {
            return decodeURIComponent(escape(atob(str)));
        }

        // Load Config on Startup
        window.onload = () => {
            const cfg = JSON.parse(localStorage.getItem('ncs_gh_config') || '{}');
            if (cfg.owner && cfg.repo && cfg.token) {
                document.getElementById('ghOwner').value = cfg.owner;
                document.getElementById('ghRepo').value = cfg.repo;
                document.getElementById('ghPath').value = cfg.path || 'database.json';
                document.getElementById('ghToken').value = cfg.token;
                fetchFromGitHub();
            } else {
                toggleModal('configModal');
            }
        };

        function saveConfig() {
            const cfg = {
                owner: document.getElementById('ghOwner').value.trim(),
                repo: document.getElementById('ghRepo').value.trim(),
                path: document.getElementById('ghPath').value.trim() || 'database.json',
                token: document.getElementById('ghToken').value.trim()
            };
            localStorage.setItem('ncs_gh_config', JSON.stringify(cfg));
            toggleModal('configModal');
            fetchFromGitHub();
        }

        function setStatus(text, isError = false) {
            const el = document.getElementById('syncStatus');
            el.innerText = text;
            el.className = `text-xs px-3 py-1 rounded-full ${isError ? 'bg-red-600 text-white' : 'bg-emerald-600 text-white'}`;
        }

        // Fetch JSON Data from GitHub Repository
        async function fetchFromGitHub() {
            const cfg = JSON.parse(localStorage.getItem('ncs_gh_config') || '{}');
            if (!cfg.token) return;

            setStatus('Syncing...');
            const url = `https://api.github.com/repos/${cfg.owner}/${cfg.repo}/contents/${cfg.path}`;

            try {
                const res = await fetch(url, {
                    headers: {
                        'Authorization': `Bearer ${cfg.token}`,
                        'Accept': 'application/vnd.github.v3+json'
                    },
                    cache: 'no-store'
                });

                if (res.status === 404) {
                    // Initialize file if it does not exist
                    await pushToGitHub('Initialize NCS Sargodha Database');
                    return;
                }

                if (!res.ok) throw new Error(`GitHub API Error: ${res.status}`);

                const data = await res.json();
                currentSha = data.sha;
                const decodedContent = decodeBase64(data.content);
                db = JSON.parse(decodedContent);
                
                // Ensure schema integrity
                db.students = db.students || [];
                db.staff = db.staff || [];
                db.fees = db.fees || [];

                renderTables();
                setStatus('Connected & Synced');
            } catch (err) {
                console.error(err);
                setStatus('Sync Failed', true);
                alert('Failed to connect to GitHub. Check your Owner, Repo, and Token permissions.');
            }
        }

        // Push Updated JSON Data to GitHub Repository
        async function pushToGitHub(commitMessage) {
            const cfg = JSON.parse(localStorage.getItem('ncs_gh_config') || '{}');
            setStatus('Saving to GitHub...');
            const url = `https://api.github.com/repos/${cfg.owner}/${cfg.repo}/contents/${cfg.path}`;

            const payload = {
                message: commitMessage,
                content: encodeBase64(JSON.stringify(db, null, 2)),
                ...(currentSha && { sha: currentSha })
            };

            try {
                const res = await fetch(url, {
                    method: 'PUT',
                    headers: {
                        'Authorization': `Bearer ${cfg.token}`,
                        'Accept': 'application/vnd.github.v3+json',
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify(payload)
                });

                if (!res.ok) throw new Error(`Commit Failed: ${res.status}`);

                const result = await res.json();
                currentSha = result.content.sha;
                renderTables();
                setStatus('Saved & Synced');
            } catch (err) {
                console.error(err);
                setStatus('Save Error', true);
                alert('Error saving to GitHub. Another user may have updated the file—refreshing data.');
                fetchFromGitHub();
            }
        }

        // CRUD Operations
        async function addStudent(e) {
            e.preventDefault();
            db.students.push({
                id: Date.now(),
                roll: document.getElementById('stRoll').value.trim(),
                name: document.getElementById('stName').value.trim(),
                grade: document.getElementById('stClass').value.trim(),
                phone: document.getElementById('stPhone').value.trim()
            });
            e.target.reset();
            toggleModal('studentModal');
            await pushToGitHub('Add student record via NCS Portal');
        }

        async function addStaff(e) {
            e.preventDefault();
            db.staff.push({
                id: Date.now(),
                empId: document.getElementById('sfId').value.trim(),
                name: document.getElementById('sfName').value.trim(),
                role: document.getElementById('sfRole').value.trim(),
                dept: document.getElementById('sfDept').value.trim()
            });
            e.target.reset();
            toggleModal('staffModal');
            await pushToGitHub('Add staff record via NCS Portal');
        }

        async function addFee(e) {
            e.preventDefault();
            db.fees.push({
                id: Date.now(),
                receipt: 'REC-' + Math.floor(100000 + Math.random() * 900000),
                roll: document.getElementById('feRoll').value.trim(),
                name: document.getElementById('feName').value.trim(),
                month: document.getElementById('feMonth').value.trim(),
                amount: Number(document.getElementById('feAmount').value)
            });
            e.target.reset();
            toggleModal('feeModal');
            await pushToGitHub('Record fee payment via NCS Portal');
        }

        async function deleteRecord(type, id) {
            if (!confirm('Delete this record permanently from GitHub?')) return;
            db[type] = db[type].filter(item => item.id !== id);
            await pushToGitHub(`Delete ${type} record via NCS Portal`);
        }

        // Render UI Tables & Stats
        function renderTables() {
            const query = document.getElementById('searchStudent').value.toLowerCase();

            // Students
            const filteredStudents = db.students.filter(s => 
                s.name.toLowerCase().includes(query) || s.roll.toLowerCase().includes(query)
            );
            document.getElementById('studentTableBody').innerHTML = filteredStudents.map(s => `
                <tr class="hover:bg-slate-50">
                    <td class="p-3 font-mono font-semibold text-blue-900">${s.roll}</td>
                    <td class="p-3 font-medium">${s.name}</td>
                    <td class="p-3">${s.grade}</td>
                    <td class="p-3">${s.phone}</td>
                    <td class="p-3 text-right">
                        <button onclick="deleteRecord('students', ${s.id})" class="text-red-600 hover:underline text-xs">Delete</button>
                    </td>
                </tr>
            `).join('');

            // Staff
            document.getElementById('staffTableBody').innerHTML = db.staff.map(sf => `
                <tr class="hover:bg-slate-50">
                    <td class="p-3 font-mono font-semibold text-emerald-800">${sf.empId}</td>
                    <td class="p-3 font-medium">${sf.name}</td>
                    <td class="p-3">${sf.role}</td>
                    <td class="p-3">${sf.dept}</td>
                    <td class="p-3 text-right">
                        <button onclick="deleteRecord('staff', ${sf.id})" class="text-red-600 hover:underline text-xs">Delete</button>
                    </td>
                </tr>
            `).join('');

            // Fees
            document.getElementById('feeTableBody').innerHTML = db.fees.map(f => `
                <tr class="hover:bg-slate-50">
                    <td class="p-3 font-mono text-xs">${f.receipt}</td>
                    <td class="p-3 font-semibold">${f.roll}</td>
                    <td class="p-3">${f.name}</td>
                    <td class="p-3">${f.month}</td>
                    <td class="p-3 font-bold text-emerald-700">Rs. ${f.amount.toLocaleString()}</td>
                    <td class="p-3 text-right">
                        <button onclick="deleteRecord('fees', ${f.id})" class="text-red-600 hover:underline text-xs">Delete</button>
                    </td>
                </tr>
            `).join('');

            // Update Stats
            document.getElementById('statStudents').innerText = db.students.length;
            document.getElementById('statStaff').innerText = db.staff.length;
            const totalFees = db.fees.reduce((sum, item) => sum + item.amount, 0);
            document.getElementById('statFees').innerText = totalFees.toLocaleString();
        }

        // UI Helpers
        function toggleModal(id) {
            document.getElementById(id).classList.toggle('hidden');
        }

        function switchTab(tab) {
            document.querySelectorAll('.tab-view').forEach(el => el.classList.add('hidden'));
            document.getElementById(`view-${tab}`).classList.remove('hidden');

            document.querySelectorAll('.tab-btn').forEach(btn => {
                btn.classList.remove('text-blue-900', 'border-b-2', 'border-blue-900');
                btn.classList.add('text-slate-500');
            });
            const activeBtn = document.getElementById(`tab-${tab}`);
            activeBtn.classList.add('text-blue-900', 'border-b-2', 'border-blue-900');
            activeBtn.classList.remove('text-slate-500');
        }
    </script>
</body>
</html>
