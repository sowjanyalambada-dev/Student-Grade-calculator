
let students = JSON.parse(localStorage.getItem("students")) || [];

let editId = null;
let subjectChart = null;
let gradeChart = null;

let subjects = ["maths", "science", "english", "computer"];

function saveData() {
    localStorage.setItem("students", JSON.stringify(students));
}

function getTotal(student) {
    return student.maths + student.science + student.english + student.computer;
}

function getPercentage(student) {
    return getTotal(student) / 4;
}

function getGrade(student) {
    let percentage = getPercentage(student);

    if (percentage >= 90) return "A+";
    else if (percentage >= 80) return "A";
    else if (percentage >= 70) return "B";
    else if (percentage >= 60) return "C";
    else if (percentage >= 40) return "D";
    else return "F";
}

function isPassed(student) {
    return subjects.every(subject => student[subject] >= 35);
}

function openForm(id = null) {
    editId = id;

    document.getElementById("studentForm").reset();

    if (id !== null) {
        let student = students.find(s => s.id === id);

        if (!student) return;

        document.getElementById("studentName").value = student.name;
        document.getElementById("maths").value = student.maths;
        document.getElementById("science").value = student.science;
        document.getElementById("english").value = student.english;
        document.getElementById("computer").value = student.computer;
        document.getElementById("studyHours").value = student.studyHours;

        document.getElementById("formTitle").innerText = "Update Student";
    } else {
        document.getElementById("formTitle").innerText = "Add Student";
    }

    document.getElementById("studentModal").style.display = "flex";
}

function closeForm() {
    document.getElementById("studentModal").style.display = "none";
    editId = null;
}

document.getElementById("studentForm").addEventListener("submit", function(e) {
    e.preventDefault();

    let student = {
        id: editId === null ? Date.now() : editId,
        name: document.getElementById("studentName").value.trim(),
        maths: Number(document.getElementById("maths").value),
        science: Number(document.getElementById("science").value),
        english: Number(document.getElementById("english").value),
        computer: Number(document.getElementById("computer").value),
        studyHours: Number(document.getElementById("studyHours").value)
    };

    if (!student.name) {
        alert("Please enter student name");
        return;
    }

    if (editId === null) {
        students.push(student);
        alert("Student added successfully");
    } else {
        let index = students.findIndex(s => s.id === editId);
        students[index] = student;
        alert("Student updated successfully");
    }

    saveData();
    closeForm();
    updateDashboard();
});

function displayStudents() {
    let table = document.getElementById("studentTable");
    let search = document.getElementById("searchInput").value.toLowerCase();
    let filter = document.getElementById("gradeFilter").value;

    table.innerHTML = "";

    let result = students.filter(student => {
        let nameMatch = student.name.toLowerCase().includes(search);
        let gradeMatch = filter === "All" || getGrade(student) === filter;

        return nameMatch && gradeMatch;
    });

    document.getElementById("emptyMessage").style.display =
        result.length === 0 ? "block" : "none";

    result.forEach(student => {
        let grade = getGrade(student);
        let gradeClass = grade === "A+" ? "A" : grade;

        let row = document.createElement("tr");

        let name = document.createElement("td");
        name.textContent = student.name;

        row.appendChild(name);

        subjects.forEach(subject => {
            let cell = document.createElement("td");
            cell.textContent = student[subject];
            row.appendChild(cell);
        });

        let total = document.createElement("td");
        total.textContent = getTotal(student) + "/400";
        row.appendChild(total);

        let percentage = document.createElement("td");
        percentage.textContent = getPercentage(student).toFixed(1) + "%";
        row.appendChild(percentage);

        let gradeCell = document.createElement("td");
        let gradeSpan = document.createElement("span");

        gradeSpan.className = "grade grade-" + gradeClass;
        gradeSpan.textContent = grade;

        gradeCell.appendChild(gradeSpan);
        row.appendChild(gradeCell);

        let action = document.createElement("td");

        let edit = document.createElement("button");
        edit.textContent = "Edit";
        edit.className = "action-btn edit-btn";

        edit.onclick = function() {
            openForm(student.id);
        };

        let remove = document.createElement("button");
        remove.textContent = "Delete";
        remove.className = "action-btn delete-btn";

        remove.onclick = function() {
            deleteStudent(student.id);
        };

        action.appendChild(edit);
        action.appendChild(remove);

        row.appendChild(action);
        table.appendChild(row);
    });
}

function deleteStudent(id) {
    let answer = confirm("Do you want to delete this student?");

    if (answer) {
        students = students.filter(s => s.id !== id);
        saveData();
        updateDashboard();
    }
}

function updateDashboard() {
    let total = students.length;
    let average = 0;
    let passed = 0;

    if (total > 0) {
        let marks = students.reduce((sum, student) => sum + getPercentage(student), 0);

        average = marks / total;
        passed = students.filter(isPassed).length;
    }

    let passPercentage = total === 0 ? 0 : (passed / total) * 100;

    let topper = [...students].sort((a, b) => getPercentage(b) - getPercentage(a))[0];

    document.getElementById("totalStudents").innerText = total;
    document.getElementById("classAverage").innerText = average.toFixed(1) + "%";
    document.getElementById("passPercentage").innerText = passPercentage.toFixed(1) + "%";
    document.getElementById("topperName").innerText = topper ? topper.name : "-";

    displayStudents();
    updateCharts();
    updateSubjectAnalysis();
    updateStudyRecommendations();
    updateLeaderboard();
}

function updateCharts() {
    let averages = subjects.map(subject => {
        if (students.length === 0) return 0;

        let total = students.reduce((sum, student) => sum + student[subject], 0);
        return total / students.length;
    });

    let grades = ["A+", "A", "B", "C", "D", "F"];

    let gradeCounts = grades.map(grade => {
        return students.filter(student => getGrade(student) === grade).length;
    });

    if (subjectChart) subjectChart.destroy();
    if (gradeChart) gradeChart.destroy();

    subjectChart = new Chart(document.getElementById("subjectChart"), {
        type: "bar",

        data: {
            labels: ["Maths", "Science", "English", "Computer"],

            datasets: [{
                label: "Average Marks",
                data: averages,
                backgroundColor: ["#635bdb", "#38bdf8", "#34d399", "#fbbf24"],
                borderRadius: 7
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,

            scales: {
                y: {
                    beginAtZero: true,
                    max: 100
                }
            }
        }
    });

    gradeChart = new Chart(document.getElementById("gradeChart"), {
        type: "doughnut",

        data: {
            labels: grades,

            datasets: [{
                data: gradeCounts,
                backgroundColor: [
                    "#16a34a", "#38bdf8", "#635bdb",
                    "#fbbf24", "#f97316", "#ef4444"
                ]
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false
        }
    });
}

function updateSubjectAnalysis() {
    let box = document.getElementById("subjectAnalysis");
    box.innerHTML = "";

    if (students.length === 0) {
        box.innerHTML = "<div class='analysis-item'>No student data available.</div>";
        return;
    }

    let result = subjects.map(subject => {
        let total = students.reduce((sum, student) => sum + student[subject], 0);

        return {
            name: subject.charAt(0).toUpperCase() + subject.slice(1),
            average: total / students.length
        };
    });

    result.sort((a, b) => a.average - b.average);

    result.forEach(subject => {
        let message = "Good performance";

        if (subject.average < 50) {
            message = "Needs improvement";
        } else if (subject.average < 70) {
            message = "Average performance";
        }

        box.innerHTML += `
            <div class="analysis-item">
                <strong>${subject.name}</strong>
                <span style="float:right">${subject.average.toFixed(1)}%</span>
                <p>${message}</p>
            </div>
        `;
    });
}

function updateStudyRecommendations() {
    let box = document.getElementById("studyRecommendations");
    box.innerHTML = "";

    if (students.length === 0) {
        box.innerHTML = "<div class='analysis-item'>No student data available.</div>";
        return;
    }

    students.forEach(student => {
        let weak = subjects.filter(subject => student[subject] < 60);

        let message = "Great job! Continue your regular study routine.";

        if (weak.length > 0) {
            let names = weak.map(subject =>
                subject.charAt(0).toUpperCase() + subject.slice(1)
            );

            let extraHours = Math.max(1, 2 - Math.floor(student.studyHours / 4));

            message = "Focus more on " + names.join(", ") +
                ". Try studying " + extraHours + " extra hour(s) daily.";
        }

        box.innerHTML += `
            <div class="analysis-item">
                <strong>${student.name}</strong>
                <p>${message}</p>
            </div>
        `;
    });
}

function updateLeaderboard() {
    let box = document.getElementById("leaderboardList");
    box.innerHTML = "";

    let ranking = [...students].sort((a, b) => getPercentage(b) - getPercentage(a));

    if (ranking.length === 0) {
        box.innerHTML = "<div class='analysis-item'>No students available.</div>";
        return;
    }

    ranking.forEach((student, index) => {
        let grade = getGrade(student);
        let gradeClass = grade === "A+" ? "A" : grade;

        box.innerHTML += `
            <div class="leader-item">
                <div>
                    <span class="leader-rank">#${index + 1}</span>
                    <strong>${student.name}</strong>
                </div>

                <div>
                    <strong>${getPercentage(student).toFixed(1)}%</strong>
                    <span class="grade grade-${gradeClass}">${grade}</span>
                </div>
            </div>
        `;
    });
}

document.getElementById("studentModal").addEventListener("click", function(e) {
    if (e.target === this) {
        closeForm();
    }
});

updateDashboard();
