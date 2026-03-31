let selectedFile = null;

const fileInput = document.getElementById("file");
const dropZone = document.getElementById("dropZone");

// Click to select
dropZone.onclick = () => fileInput.click();

// Manual file select
fileInput.addEventListener("change", (e) => {
    selectedFile = e.target.files[0];
    dropZone.innerHTML = "✅ " + selectedFile.name;
});

// Drag over
dropZone.addEventListener("dragover", (e) => {
    e.preventDefault();
    dropZone.style.background = "rgba(255,255,255,0.2)";
});

// Drag leave
dropZone.addEventListener("dragleave", () => {
    dropZone.style.background = "transparent";
});

// Drop file
dropZone.addEventListener("drop", (e) => {
    e.preventDefault();
    selectedFile = e.dataTransfer.files[0];
    dropZone.innerHTML = "✅ " + selectedFile.name;
});

// 🔥 FINAL ANALYZE FUNCTION
async function analyze() {

    if (!selectedFile) {
        alert("Upload a file first");
        return;
    }

    let jd = document.getElementById("jd").value;

    if (!jd.trim()) {
        alert("Enter job description");
        return;
    }

    let formData = new FormData();
    formData.append("file", selectedFile);
    formData.append("job_description", jd);

    try {
        let res = await fetch("http://127.0.0.1:8000/analyze", {
            method: "POST",
            body: formData
        });

        let data = await res.json();

        console.log("RESPONSE:", data); // 🔥 DEBUG

        let resultDiv = document.getElementById("result");
        resultDiv.classList.remove("hidden");

        // 🔥 ALWAYS SHOW OUTPUT (no blank UI)
        resultDiv.innerHTML = `
            <h2>📊 Score: ${data.score}%</h2>

            <h3>📌 Section Details</h3>
            <pre>${JSON.stringify(data.details, null, 2)}</pre>

            <h3>💡 Suggestions</h3>
            <ul>
                ${data.feedback && data.feedback.length > 0
                    ? data.feedback.map(f => `<li>${f}</li>`).join("")
                    : "<li>Good resume. Minor improvements possible.</li>"
                }
            </ul>
        `;

    } catch (err) {
        console.error("ERROR:", err);
        alert("Backend error or not running");
    }
}