document.getElementById("analyzeBtn").addEventListener("click", analyzeResume);

async function analyzeResume() {
  const fileInput = document.getElementById("resumeFile");
  const jobDesc = document.getElementById("jobDesc").value;
  const resultBox = document.getElementById("resultBox");

  if (fileInput.files.length === 0) {
    alert("Please upload a resume PDF!");
    return;
  }

  if (jobDesc.trim() === "") {
    alert("Please enter a job description!");
    return;
  }

  const formData = new FormData();
  formData.append("resume", fileInput.files[0]);
  formData.append("job_description", jobDesc);

  resultBox.style.display = "block";
  resultBox.innerHTML = "⏳ Analyzing your resume...";
  resultBox.scrollIntoView({ behavior: "smooth", block: "start" });

  try {
    const response = await fetch("http://127.0.0.1:8000/analyze", {
      method: "POST",
      body: formData
    });

    const data = await response.json();

    let skillBars = "";
    for (let skill in data.skill_percentages) {
      let percent = data.skill_percentages[skill];
      skillBars += `
        <div style="margin-bottom:10px;">
          <b>${skill.toUpperCase()}</b>
          <div style="background:#ddd;border-radius:8px;">
            <div style="
              width:${percent}%;
              background:#007bff;
              padding:6px;
              border-radius:8px;
              color:white;
              font-size:12px;">
              ${percent}%
            </div>
          </div>
        </div>
      `;
    }

    resultBox.innerHTML = `
      <b>✅ Fit Score:</b> ${data.fit_score}%<br><br>

      <b>📊 Skill Match Breakdown</b><br><br>
      ${skillBars}

      <br>
      <a href="../${data.pdf_saved_at}" target="_blank">
        ⬇ Download Resume
      </a>
    `;

    resultBox.scrollIntoView({ behavior: "smooth", block: "start" });

  } catch (error) {
    resultBox.innerHTML = "❌ Error analyzing resume.";
  }
}
