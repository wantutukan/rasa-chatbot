// ==========================
// CORE UI
// ==========================

function setTitle(title) {
    const el = document.getElementById("table-title");
    if (el) el.innerText = title;
}

function setContent(html) {
    const el = document.getElementById("table-content");
    if (el) el.innerHTML = html;
}

// ==========================
// MODAL SYSTEM
// ==========================

function openModal(title, fields, onSubmit, defaultData = {}) {

    let formHtml = fields.map(f => `
        <div style="margin-bottom:10px;">
            <label>${f.label}</label><br>
            <input id="field_${f.name}"
                value="${defaultData[f.name] || ''}"
                style="width:100%;padding:8px;">
        </div>
    `).join("");

    document.getElementById("modal").innerHTML = `
        <div style="position:fixed;top:0;left:0;width:100%;height:100%;
        background:rgba(0,0,0,0.5);display:flex;justify-content:center;align-items:center;z-index:9999">

            <div style="background:#fff;padding:20px;width:420px;border-radius:10px;">
                <h3>${title}</h3>

                ${formHtml}

                <button onclick="submitModal()">Simpan</button>
                <button onclick="closeModal()">Batal</button>
            </div>
        </div>
    `;

    window.modalSubmit = onSubmit;
}

function submitModal() {
    if (window.modalSubmit) window.modalSubmit();
}

function closeModal() {
    document.getElementById("modal").innerHTML = "";
}

// ==========================
// SEARCH
// ==========================

document.addEventListener("input", (e) => {
    if (e.target.id === "searchInput") {
        let filter = e.target.value.toLowerCase();
        document.querySelectorAll("tbody tr").forEach(row => {
            row.style.display = row.innerText.toLowerCase().includes(filter) ? "" : "none";
        });
    }
});

// ==========================
// DASHBOARD
// ==========================

function loadDashboard() {

    setTitle("Dashboard");

    // sembunyikan search
    document.getElementById("searchInput").style.display = "none";

    setContent(`

        <div class="dashboard-grid">

            <div class="dashboard-box">
                <h3>🤖 Status Bot</h3>
                <p>Bot berjalan normal</p>
            </div>

            <div class="dashboard-box">
                <h3>📈 Confidence NLP</h3>
                <p>Model NLP memiliki akurasi tinggi</p>
            </div>

            <div class="dashboard-box">
                <h3>⚠️ Pertanyaan Gagal</h3>
                <p>Cek fallback untuk menambah intent baru</p>
            </div>

            <div class="dashboard-box">
                <h3>📝 Aktivitas</h3>
                <p>Kelola jadwal konsultasi dan silabus</p>
            </div>

        </div>

    `);
}
// ==========================
// FALLBACK
// ==========================

function loadFallback() {
    setTitle("Fallback");
    document.getElementById("searchInput").style.display = "block";
    fetch("/api/fallback")
        .then(r => r.json())
        .then(data => {

            let html = `
            <table>
            <thead>
                <tr>
                    <th>No</th>
                    <th>Pertanyaan</th>
                    <th>Jumlah</th>
                    <th>Aksi</th>
                </tr>
            </thead>
            <tbody>
            `;

            data.data.forEach((item, i) => {
                html += `
                <tr>
                    <td>${i + 1}</td>
                    <td>${item[0]}</td>
                    <td>${item[1]}</td>
                    <td>
                        <button onclick="deleteFallback('${item[0]}')">Hapus</button>
                    </td>
                </tr>`;
            });

            html += "</tbody></table>";
            setContent(html);
        });
}

function deleteFallback(q) {
    fetch("/api/fallback/delete", {
        method: "POST",
        headers: {"Content-Type":"application/json"},
        body: JSON.stringify({ pertanyaan: q })
    }).then(loadFallback);
}

// ==========================
// CHAT LOGS
// ==========================

function loadChatLogs() {

    setTitle("Chat Logs");
    document.getElementById("searchInput").style.display = "block";
    fetch("/api/chatlogs")
        .then(r => r.json())
        .then(data => {

            let html = `
            <table>
            <thead>
                <tr>
                    <th>User</th>
                    <th>Bot</th>
                    <th>Confidence</th>
                    <th>Waktu</th>
                    <th>Aksi</th>
                </tr>
            </thead>
            <tbody>
            `;

            data.data.forEach(item => {
                html += `
                <tr>
                    <td>${item[0]}</td>
                    <td>${item[1]}</td>
                    <td>${item[2]}</td>
                    <td>${item[3]}</td>
                    <td>
                        <button onclick="deleteChatLog('${item[0]}','${item[3]}')">Hapus</button>
                    </td>
                </tr>`;
            });

            html += "</tbody></table>";
            setContent(html);
        });
}

function deleteChatLog(msg, time) {
    fetch("/api/chatlogs/delete", {
        method: "POST",
        headers: {"Content-Type":"application/json"},
        body: JSON.stringify({
            user_message: msg,
            created_at: time
        })
    }).then(loadChatLogs);
}

// ==========================
// FAQ
// ==========================

function loadFAQ() {

    setTitle("FAQ");
    document.getElementById("searchInput").style.display = "block";
    fetch("/api/faq")
        .then(r => r.json())
        .then(data => {

            let html = `<button onclick="addFAQ()">+ Tambah</button>
            <table><thead>
            <tr><th>No</th><th>Pertanyaan</th><th>Jawaban</th><th>Aksi</th></tr>
            </thead><tbody>`;

            data.data.forEach((item, i) => {
                html += `
                <tr>
                    <td>${i + 1}</td>
                    <td>${item[1]}</td>
                    <td>${item[2]}</td>
                    <td>
                        <button onclick="editFAQ(${item[0]})">Edit</button>
                        <button onclick="deleteFAQ(${item[0]})">Hapus</button>
                    </td>
                </tr>`;
            });

            html += "</tbody></table>";
            setContent(html);
        });
}

function addFAQ() {
    openModal("Tambah FAQ",
        [
            { name: "pertanyaan", label: "Pertanyaan" },
            { name: "jawaban", label: "Jawaban" }
        ],
        () => {
            fetch("/api/faq/add", {
                method: "POST",
                headers: {"Content-Type":"application/json"},
                body: JSON.stringify({
                    pertanyaan: field_pertanyaan.value,
                    jawaban: field_jawaban.value
                })
            }).then(() => {
                closeModal();
                loadFAQ();
            });
        }
    );
}

function editFAQ(id) {
    fetch("/api/faq")
        .then(r => r.json())
        .then(res => {

            let data = res.data.find(x => x[0] == id);

            openModal("Edit FAQ",
                [
                    { name: "pertanyaan", label: "Pertanyaan" },
                    { name: "jawaban", label: "Jawaban" }
                ],
                () => {
                    fetch(`/api/faq/update/${id}`, {
                        method: "POST",
                        headers: {"Content-Type":"application/json"},
                        body: JSON.stringify({
                            pertanyaan: field_pertanyaan.value,
                            jawaban: field_jawaban.value
                        })
                    }).then(() => {
                        closeModal();
                        loadFAQ();
                    });
                },
                {
                    pertanyaan: data[1],
                    jawaban: data[2]
                }
            );
        });
}

function deleteFAQ(id) {
    fetch(`/api/faq/delete/${id}`).then(loadFAQ);
}

// ==========================
// GLOSARIUM
// ==========================

function loadGlosarium() {

    setTitle("Glosarium");
    document.getElementById("searchInput").style.display = "block";

    fetch("/api/glosarium")
        .then(r => r.json())
        .then(data => {

            let html = `<button onclick="addGlosarium()">+ Tambah</button>
            <table><thead>
            <tr><th>No</th><th>Istilah</th><th>Deskripsi</th><th>Aksi</th></tr>
            </thead><tbody>`;

            data.data.forEach((item, i) => {
                html += `
                <tr>
                    <td>${i + 1}</td>
                    <td>${item[1]}</td>
                    <td>${item[2]}</td>
                    <td>
                        <button onclick="editGlosarium(${item[0]})">Edit</button>
                        <button onclick="deleteGlosarium(${item[0]})">Hapus</button>
                    </td>
                </tr>`;
            });

            html += "</tbody></table>";
            setContent(html);
        });
}

function addGlosarium() {
    openModal("Tambah Glosarium",
        [
            { name: "istilah", label: "Istilah" },
            { name: "deskripsi", label: "Deskripsi" }
        ],
        () => {
            fetch("/api/glosarium/add", {
                method: "POST",
                headers: {"Content-Type":"application/json"},
                body: JSON.stringify({
                    istilah: field_istilah.value,
                    deskripsi: field_deskripsi.value
                })
            }).then(() => {
                closeModal();
                loadGlosarium();
            });
        }
    );
}

function editGlosarium(id) {
    fetch("/api/glosarium")
        .then(r => r.json())
        .then(res => {

            let data = res.data.find(x => x[0] == id);

            openModal("Edit Glosarium",
                [
                    { name: "istilah", label: "Istilah" },
                    { name: "deskripsi", label: "Deskripsi" }
                ],
                () => {
                    fetch(`/api/glosarium/update/${id}`, {
                        method: "POST",
                        headers: {"Content-Type":"application/json"},
                        body: JSON.stringify({
                            istilah: field_istilah.value,
                            deskripsi: field_deskripsi.value
                        })
                    }).then(() => {
                        closeModal();
                        loadGlosarium();
                    });
                },
                {
                    istilah: data[1],
                    deskripsi: data[2]
                }
            );
        });
}

function deleteGlosarium(id) {
    fetch(`/api/glosarium/delete/${id}`).then(loadGlosarium);
}

// ==========================
// SILABUS (FIX EDIT + DELETE)
// ==========================

function loadSilabus() {

    setTitle("Silabus");
    document.getElementById("searchInput").style.display = "block";
    fetch("/api/silabus")
        .then(r => r.json())
        .then(data => {

            let html = `<button onclick="addSilabus()">+ Tambah</button>
            <table><thead>
            <tr><th>No</th><th>Mata Kuliah</th><th>Materi</th><th>Aksi</th></tr>
            </thead><tbody>`;

            data.data.forEach((item, i) => {
                html += `
                <tr>
                    <td>${i + 1}</td>
                    <td>${item[1]}</td>
                    <td>${item[2]}</td>
                    <td>
                        <button onclick="editSilabus(${item[0]})">Edit</button>
                        <button onclick="deleteSilabus(${item[0]})">Hapus</button>
                    </td>
                </tr>`;
            });

            html += "</tbody></table>";
            setContent(html);
        });
}

function addSilabus() {
    openModal("Tambah Silabus",
        [
            { name: "nama_mk", label: "Mata Kuliah" },
            { name: "materi", label: "Materi" }
        ],
        () => {
            fetch("/api/silabus/add", {
                method: "POST",
                headers: {"Content-Type":"application/json"},
                body: JSON.stringify({
                    nama_mk: field_nama_mk.value,
                    materi: field_materi.value
                })
            }).then(() => {
                closeModal();
                loadSilabus();
            });
        }
    );
}

function editSilabus(id) {
    fetch("/api/silabus")
        .then(r => r.json())
        .then(res => {
            let data = res.data.find(x => x[0] == id);

            openModal("Edit Silabus",
                [
                    { name: "nama_mk", label: "Mata Kuliah" },
                    { name: "materi", label: "Materi" }
                ],
                () => {
                    fetch(`/api/silabus/update/${id}`, {
                        method: "POST",
                        headers: {"Content-Type":"application/json"},
                        body: JSON.stringify({
                            nama_mk: field_nama_mk.value,
                            materi: field_materi.value
                        })
                    }).then(() => {
                        closeModal();
                        loadSilabus();
                    });
                },
                {
                    nama_mk: data[1],
                    materi: data[2]
                }
            );
        });
}

function deleteSilabus(id) {
    fetch(`/api/silabus/delete/${id}`).then(loadSilabus);
}


// ==========================
// KONSULTASI
// ==========================

function loadKonsultasi() {

    setTitle("Konsultasi");
    document.getElementById("searchInput").style.display = "block";
    fetch("/api/konsultasi")
        .then(r => r.json())
        .then(data => {

            let html = `
            <button onclick="addKonsultasi()">
                + Tambah
            </button>

            <table>

            <thead>
                <tr>
                    <th>No</th>
                    <th>Nama Konsultasi</th>
                    <th>Aksi</th>
                </tr>
            </thead>

            <tbody>
            `;

            data.data.forEach((item, i) => {

                html += `
                <tr>

                    <td>${i + 1}</td>

                    <td>${item[1]}</td>

                    <td>

                        <button onclick="editKonsultasi(${item[0]})">
                            Edit
                        </button>

                        <button onclick="deleteKonsultasi(${item[0]})">
                            Hapus
                        </button>

                    </td>

                </tr>
                `;
            });

            html += `
            </tbody>
            </table>
            `;

            setContent(html);
        });
}


// ==========================
// TAMBAH
// ==========================

function addKonsultasi() {

    openModal(
        "Tambah Konsultasi",

        [
            {
                name: "nama_konsultasi",
                label: "Nama Konsultasi"
            }
        ],

        () => {

            fetch("/api/konsultasi/add", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({

                    nama_konsultasi:
                        document.getElementById(
                            "field_nama_konsultasi"
                        ).value

                })

            })

            .then(r => r.json())

            .then(() => {

                alert("Data berhasil ditambah");

                closeModal();

                loadKonsultasi();

            })

            .catch(err => {

                console.log(err);

                alert("Gagal tambah data");

            });

        }
    );
}


// ==========================
// EDIT
// ==========================

function editKonsultasi(id) {

    fetch("/api/konsultasi")

        .then(r => r.json())

        .then(res => {

            const data = res.data.find(x => x[0] == id);

            if (!data) {

                alert("Data tidak ditemukan");

                return;
            }

            openModal(
                "Edit Konsultasi",

                [
                    {
                        name: "nama_konsultasi",
                        label: "Nama Konsultasi"
                    }
                ],

                () => {

                    fetch(`/api/konsultasi/update/${id}`, {

                        method: "POST",

                        headers: {
                            "Content-Type": "application/json"
                        },

                        body: JSON.stringify({

                            nama_konsultasi:
                                document.getElementById(
                                    "field_nama_konsultasi"
                                ).value

                        })

                    })

                    .then(r => r.json())

                    .then(() => {

                        alert("Data berhasil diupdate");

                        closeModal();

                        loadKonsultasi();

                    })

                    .catch(err => {

                        console.log(err);

                        alert("Gagal update data");

                    });

                },

                {
                    nama_konsultasi: data[1]
                }
            );
        });
}


// ==========================
// DELETE
// ==========================

function deleteKonsultasi(id) {

    if (!confirm("Yakin hapus data?")) {
        return;
    }

    fetch(`/api/konsultasi/delete/${id}`)

        .then(r => r.json())

        .then(() => {

            alert("Data berhasil dihapus");

            loadKonsultasi();

        })

        .catch(err => {

            console.log(err);

            alert("Gagal hapus data");

        });
}


// ==========================
// AKTIVITAS
// ==========================

function loadAktivitas() {

    setTitle("Aktivitas");
    document.getElementById("searchInput").style.display = "block";
    fetch("/api/aktivitas")
        .then(r => r.json())
        .then(data => {

            let html = `
            <button onclick="addAktivitas()">+ Tambah</button>

            <table>
            <thead>
                <tr>
                    <th>No</th>
                    <th>Judul</th>
                    <th>Deskripsi</th>
                    <th>Tanggal</th>
                    <th>Silabus</th>
                    <th>Konsultasi</th>
                    <th>Aksi</th>
                </tr>
            </thead>
            <tbody>
            `;

            data.data.forEach((item, i) => {

                html += `
                <tr>
                    <td>${i + 1}</td>
                    <td>${item[1]}</td>
                    <td>${item[2]}</td>
                    <td>${item[3]}</td>
                    <td>${item[4] || "-"}</td>
                    <td>${item[5] || "-"}</td>

                    <td>
                        <button onclick="editAktivitas(${item[0]})">
                            Edit
                        </button>

                        <button onclick="deleteAktivitas(${item[0]})">
                            Hapus
                        </button>
                    </td>
                </tr>
                `;
            });

            html += "</tbody></table>";

            setContent(html);
        });
}


// FORMAT DATETIME MYSQL
function mysqlDate(dateInput) {

    const d = new Date(dateInput);

    const year = d.getFullYear();

    const month = String(d.getMonth() + 1)
        .padStart(2, "0");

    const day = String(d.getDate())
        .padStart(2, "0");

    return `${year}-${month}-${day} 00:00:00`;
}


// ==========================
// TAMBAH
// ==========================

function addAktivitas() {

    openModal(
        "Tambah Aktivitas",
        [
            { name: "judul", label: "Judul" },
            { name: "deskripsi", label: "Deskripsi" },
            { name: "tanggal", label: "Tanggal (YYYY-MM-DD)" },
            { name: "silabus_id", label: "Silabus ID" },
            { name: "konsultasi_id", label: "Konsultasi ID" }
        ],

        () => {

            const payload = {

                judul:
                    document.getElementById("field_judul").value,

                deskripsi:
                    document.getElementById("field_deskripsi").value,

                tanggal:
                    mysqlDate(
                        document.getElementById("field_tanggal").value
                    ),

                silabus_id:
                    document.getElementById("field_silabus_id").value,

                konsultasi_id:
                    document.getElementById("field_konsultasi_id").value
            };

            fetch("/api/aktivitas/add", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify(payload)

            })
            .then(r => r.json())

            .then(res => {

                alert("Data berhasil ditambah");

                closeModal();

                loadAktivitas();

            })

            .catch(err => {

                console.log(err);

                alert("Gagal tambah data");

            });

        }
    );
}


// ==========================
// EDIT
// ==========================

function editAktivitas(id) {

    fetch("/api/aktivitas")

        .then(r => r.json())

        .then(res => {

            const data = res.data.find(x => x[0] == id);

            if (!data) {

                alert("Data tidak ditemukan");

                return;
            }

            let tanggal = "";

            if (data[3]) {

                const d = new Date(data[3]);

                tanggal =
                    d.getFullYear() + "-" +
                    String(d.getMonth() + 1).padStart(2, "0") + "-" +
                    String(d.getDate()).padStart(2, "0");
            }

            openModal(
                "Edit Aktivitas",

                [
                    { name: "judul", label: "Judul" },
                    { name: "deskripsi", label: "Deskripsi" },
                    { name: "tanggal", label: "Tanggal" },
                    { name: "silabus_id", label: "Silabus ID" },
                    { name: "konsultasi_id", label: "Konsultasi ID" }
                ],

                () => {

                    const payload = {

                        judul:
                            document.getElementById("field_judul").value,

                        deskripsi:
                            document.getElementById("field_deskripsi").value,

                        tanggal:
                            mysqlDate(
                                document.getElementById("field_tanggal").value
                            ),

                        silabus_id:
                            document.getElementById("field_silabus_id").value,

                        konsultasi_id:
                            document.getElementById("field_konsultasi_id").value
                    };

                    fetch(`/api/aktivitas/update/${id}`, {

                        method: "POST",

                        headers: {
                            "Content-Type": "application/json"
                        },

                        body: JSON.stringify(payload)

                    })

                    .then(r => r.json())

                    .then(res => {

                        alert("Data berhasil diupdate");

                        closeModal();

                        loadAktivitas();

                    })

                    .catch(err => {

                        console.log(err);

                        alert("Gagal update data");

                    });

                },

                {
                    judul: data[1],
                    deskripsi: data[2],
                    tanggal: tanggal,
                    silabus_id: "",
                    konsultasi_id: ""
                }
            );
        });
}


// ==========================
// DELETE
// ==========================

function deleteAktivitas(id) {

    if (!confirm("Yakin hapus data?")) {
        return;
    }

    fetch(`/api/aktivitas/delete/${id}`)

        .then(r => r.json())

        .then(() => {

            alert("Data berhasil dihapus");

            loadAktivitas();

        })

        .catch(err => {

            console.log(err);

            alert("Gagal hapus data");

        });
}

function formatDate(input) {
    return new Date(input).toISOString().slice(0, 19).replace("T", " ");
}

// ==========================
// ACTIVE SIDEBAR
// ==========================

function setActiveMenu(element) {

    document.querySelectorAll(".menu li")
        .forEach(li => li.classList.remove("active"));

    element.classList.add("active");

    // auto scroll ke tabel
    document.querySelector(".table-container")
        .scrollIntoView({
            behavior: "smooth"
        });
}