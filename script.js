
const subjects = ["Python", "Maths", "English", "Physics", "Data Analytics"];

let students = [];

const csvFile = document.getElementById("csvFile");
const importButton = document.getElementById("importButton");
const uploadMessage = document.getElementById("uploadMessage");
const dashboard = document.getElementById("dashboard");

function cleanHeader(value) {
    return value.trim().toLowerCase().replace(/[^a-z0-9]/g, "");
}

function splitCSVLine(line) {
    const values = [];
    let value = "";
    let insideQuotes = false;

    for (let i = 0; i < line.length; i++) {
        const character = line[i];

        if (character === '"' && line[i + 1] === '"' && insideQuotes) {
            value += '"';
            i++;
        } else if (character === '"') {
            insideQuotes = !insideQuotes;
        } else if (character === "," && !insideQuotes) {
            values.push(value.trim());
            value = "";
        } else {
            value += character;
        }
    }

    values.push(value.trim());
    return values;
}

function calculateStudent(student) {
    const marks = subjects.map(subject => student[subject]);
    const total = marks.reduce((sum, mark) => sum + mark, 0);
    const average = total / subjects.length;

    const passed = marks.every(mark => mark >= 40) &&
        student.attendance >= 75;

    let grade = "F";

    if (average >= 90) grade = "A+";
    else if (average >= 80) grade = "A";
    else if (average >= 70) grade = "B";
    else if (average >= 60) grade = "C";
    else if (average >= 50) grade = "D";
    else if (average >= 40) grade = "E";

    return {
        ...student,
        total,
        average,
        passed,
        grade,
        highest: Math.max(...marks),
        lowest: Math.min(...marks)
    };
}

function readStudentRows(text) {
    const lines = text
        .replace(/^\uFEFF/, "")
        .replace(/\r\n/g, "\n")
        .replace(/\r/g, "\n")
        .split("\n")
        .filter(line => line.trim() !== "");

    if (lines.length < 2) {
        throw new Error("The CSV file has no student records. Please check your file.");
    }

    const headers = splitCSVLine(lines[0]).map(cleanHeader);

    const rollIndex = headers.indexOf("rollno");
    const nameIndex = headers.indexOf("studentname");
    const attendanceIndex = headers.indexOf("attendance");

    const subjectIndexes = {};

    subjects.forEach(subject => {
        subjectIndexes[subject] = headers.indexOf(cleanHeader(subject));
    });

    const missing = [];

    if (rollIndex === -1) missing.push("Roll No");
    if (nameIndex === -1) missing.push("Student Name");
    if (attendanceIndex === -1) missing.push("Attendance");

    subjects.forEach(subject => {
        if (subjectIndexes[subject] === -1) {
            missing.push(subject);
        }
    });

    if (missing.length > 0) {
        throw new Error("Missing CSV columns: " + missing.join(", "));
    }

    const rollNumbers = new Set();

    return lines.slice(1).map((line, index) => {
        const row = splitCSVLine(line);

        if (row.length < headers.length) {
            throw new Error("Incomplete data in CSV row " + (index + 2));
        }

        const rollNo = row[rollIndex];
        const name = row[nameIndex];
        const attendance = Number(String(row[attendanceIndex]).replace("%", ""));

        if (!rollNo || !name) {
            throw new Error("Missing student details in row " + (index + 2));
        }

        if (rollNumbers.has(rollNo)) {
            throw new Error("Duplicate roll number: " + rollNo);
        }

        rollNumbers.add(rollNo);

        if (!Number.isFinite(attendance) || attendance < 0 || attendance > 100) {
            throw new Error("Invalid attendance for " + name);
        }

        const student = {
            rollNo,
            name,
            attendance
        };

        subjects.forEach(subject => {
            const mark = Number(row[subjectIndexes[subject]]);

            if (!Number.isFinite(mark) || mark < 0 || mark > 100) {
                throw new Error("Invalid " + subject + " marks for " + name);
            }

            student[subject] = mark;
        });

        return calculateStudent(student);
    });
}

function showMessage(message, type = "") {
    uploadMessage.textContent = message;
    uploadMessage.className = "message " + type;
}

importButton.addEventListener("click", function () {
    const file = csvFile.files[0];

    if (!file) {
        showMessage("Please choose your student.csv file.", "error");
        return;
    }

    const reader = new FileReader();

    reader.onload = function (event) {
        try {
            const importedStudents = readStudentRows(event.target.result);

            students = importedStudents;
            dashboard.classList.remove("hidden");

            showMessage(
                "Successfully imported " + students.length + " students.",
                "success"
            );

            updateDashboard();

        } catch (error) {
            students = [];
            dashboard.classList.add("hidden");
            showMessage(error.message, "error");
        }
    };

    reader.onerror = function () {
        showMessage("Unable to read the CSV file.", "error");
    };

    reader.readAsText(file);
});

function updateDashboard() {
    const total = students.length;

    const average = students.reduce(
        (sum, student) => sum + student.average, 0
    ) / total;

    const passed = students.filter(student => student.passed).length;
    const failed = total - passed;

    const topper = [...students].sort(
        (a, b) => b.average - a.average
    )[0];

    document.getElementById("totalStudents").textContent = total;
    document.getElementById("classAverage").textContent = average.toFixed(1) + "%";
    document.getElementById("passedStudents").textContent = passed;
    document.getElementById("failedStudents").textContent = failed;
    document.getElementById("topperName").textContent = topper.name;
    document.getElementById("topperAverage").textContent =
        topper.average.toFixed(1) + "% average";

    showSubjectAverages();
    showImprovementList();
    showStudents();
}

function showSubjectAverages() {
    const chart = document.getElementById("subjectChart");
    chart.innerHTML = "";

    subjects.forEach(subject => {
        const average = students.reduce(
            (sum, student) => sum + student[subject], 0
        ) / students.length;

        const row = document.createElement("div");
        row.className = "bar-row";

        row.innerHTML = `
            <span>${subject}</span>
            <div class="bar-track">
                <div class="bar-fill" style="width:${average}%"></div>
            </div>
            <strong>${average.toFixed(1)}%</strong>
        `;

        chart.appendChild(row);
    });
}

function showImprovementList() {
    const list = document.getElementById("improvementList");
    list.innerHTML = "";

    const subjectAverages = subjects.map(subject => ({
        subject,
        average: students.reduce(
            (sum, student) => sum + student[subject], 0
        ) / students.length
    })).sort((a, b) => a.average - b.average);

    const weakest = subjectAverages[0];

    const subjectItem = document.createElement("div");
    subjectItem.className = "improvement-item";

    subjectItem.innerHTML = `
        <strong>Subject needing attention: ${weakest.subject}</strong>
        <span>Class average: ${weakest.average.toFixed(1)}%. More practice is recommended.</span>
    `;

    list.appendChild(subjectItem);

    const weakStudents = students
        .filter(student => !student.passed || student.average < 60)
        .sort((a, b) => a.average - b.average)
        .slice(0, 4);

    if (weakStudents.length === 0) {
        const item = document.createElement("div");
        item.className = "improvement-item";
        item.textContent = "All students are performing well.";
        list.appendChild(item);
    }

    weakStudents.forEach(student => {
        const weakSubject = subjects.reduce(
            (lowest, subject) =>
                student[subject] < student[lowest] ? subject : lowest,
            subjects[0]
        );

        const studyHours = Math.max(
            1,
            Math.ceil((60 - student.average) / 10)
        );

        const item = document.createElement("div");
        item.className = "improvement-item";

        item.innerHTML = `
            <strong>${escapeHTML(student.name)} (${student.rollNo})</strong>
            <span>Focus on ${weakSubject}. Suggested extra study: ${studyHours} hour(s) daily.</span>
        `;

        list.appendChild(item);
    });
}

function showStudents() {
    const search = document.getElementById("searchInput").value
        .toLowerCase().trim();

    const filter = document.getElementById("statusFilter").value;
    const sort = document.getElementById("sortSelect").value;

    let shown = students.filter(student => {
        const matchesSearch =
            student.name.toLowerCase().includes(search) ||
            String(student.rollNo).includes(search);

        const matchesFilter =
            filter === "all" ||
            (filter === "Pass" && student.passed) ||
            (filter === "Fail" && !student.passed) ||
            (filter === "low" && student.attendance < 75);

        return matchesSearch && matchesFilter;
    });

    if (sort === "high") {
        shown.sort((a, b) => b.average - a.average);
    } else if (sort === "low") {
        shown.sort((a, b) => a.average - b.average);
    } else if (sort === "name") {
        shown.sort((a, b) => a.name.localeCompare(b.name));
    } else {
        shown.sort((a, b) => Number(a.rollNo) - Number(b.rollNo));
    }

    const table = document.getElementById("studentTable");
    table.innerHTML = "";

    shown.forEach(student => {
        const row = document.createElement("tr");

        if (student.attendance < 75) {
            row.classList.add("low-attendance");
        }

        row.innerHTML = `
            <td>${escapeHTML(student.rollNo)}</td>
            <td>${escapeHTML(student.name)}</td>
            <td>${student.attendance}%</td>
            <td>${student.total}/500</td>
            <td>${student.average.toFixed(1)}%</td>
            <td>${student.grade}</td>
            <td>
                <span class="status ${student.passed ? "pass" : "fail"}">
                    ${student.passed ? "Pass" : "Fail"}
                </span>
            </td>
        `;

        table.appendChild(row);
    });

    document.getElementById("recordCount").textContent =
        "Showing " + shown.length + " of " + students.length + " students.";
}

function escapeHTML(value) {
    return String(value).replace(/[&<>"']/g, character => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[character]);
}

document.getElementById("searchInput").addEventListener("input", showStudents);
document.getElementById("statusFilter").addEventListener("change", showStudents);
document.getElementById("sortSelect").addEventListener("change", showStudents);

document.getElementById("findButton").addEventListener("click", function () {
    const rollNo = document.getElementById("rollSearch").value.trim();

    const student = students.find(
        item => String(item.rollNo) === rollNo
    );

    const details = document.getElementById("studentDetails");

    if (!rollNo) {
        details.textContent = "Please enter a roll number.";
        return;
    }

    if (!student) {
        details.textContent = "Student not found.";
        return;
    }

    const marksHTML = subjects.map(subject => `
        <div class="subject-mark">
            <span>${subject}</span>
            <strong>${student[subject]}/100</strong>
        </div>
    `).join("");

    const weakSubjects = subjects.filter(
        subject => student[subject] < 40
    );

    const lowestSubject = subjects.reduce(
        (lowest, subject) =>
            student[subject] < student[lowest] ? subject : lowest,
        subjects[0]
    );

    const suggestion = weakSubjects.length > 0
        ? "Needs to improve: " + weakSubjects.join(", ")
        : "Focus more on " + lowestSubject + " to improve the average.";

    details.innerHTML = `
        <h3>${escapeHTML(student.name)} | Roll No. ${escapeHTML(student.rollNo)}</h3>
        <div class="subject-grid">${marksHTML}</div>
        <p><strong>Attendance:</strong> ${student.attendance}%</p>
        <p><strong>Total:</strong> ${student.total}/500</p>
        <p><strong>Average:</strong> ${student.average.toFixed(1)}%</p>
        <p><strong>Highest Mark:</strong> ${student.highest}</p>
        <p><strong>Lowest Mark:</strong> ${student.lowest}</p>
        <p><strong>Grade:</strong> ${student.grade}</p>
        <p><strong>Result:</strong> ${student.passed ? "Pass" : "Fail"}</p>
        <p><strong>Suggestion:</strong> ${suggestion}</p>
    `;
});

document.getElementById("exportButton").addEventListener("click", function () {
    if (students.length === 0) return;

    const headers = [
        "Roll No",
        "Student Name",
        "Attendance",
        ...subjects,
        "Total",
        "Average",
        "Grade",
        "Result"
    ];

    const rows = students.map(student => [
        student.rollNo,
        student.name,
        student.attendance,
        ...subjects.map(subject => student[subject]),
        student.total,
        student.average.toFixed(2),
        student.grade,
        student.passed ? "Pass" : "Fail"
    ]);

    const csv = [headers, ...rows]
        .map(row => row.map(value =>
            `"${String(value).replace(/"/g, '""')}"`
        ).join(","))
        .join("\n");

    const blob = new Blob([csv], {
        type: "text/csv;charset=utf-8;"
    });

    const link = document.createElement("a");
    link.href = URL.createObjectURL(blob);
    link.download = "student_results.csv";
    link.click();

    URL.revokeObjectURL(link.href);
});
