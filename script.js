
// Subject names and their input IDs
const subjects = [
    { name: "Python", id: "python" },
    { name: "Mathematics", id: "maths" },
    { name: "English", id: "english" },
    { name: "Physics", id: "physics" },
    { name: "Data Analytics", id: "dataAnalytics" }
];

// Store all student records
let students = [];

// Store graph objects
let subjectChart;
let resultChart;
let studentChart;


// Calculate grade
function calculateGrade(average) {
    if (average >= 90) return "A+";
    if (average >= 80) return "A";
    if (average >= 70) return "B";
    if (average >= 60) return "C";
    if (average >= 50) return "D";
    return "F";
}


// Find student performance category
function getPerformance(average) {
    if (average >= 80) return "Good Performer";
    if (average >= 50) return "Average Student";
    return "Needs Improvement";
}


// Calculate required study hours
function getStudyHours(marks) {
    let average = marks.reduce((total, mark) => total + mark, 0) / marks.length;

    let hours;

    if (average >= 80) {
        hours = 1;
    } else if (average >= 60) {
        hours = 2;
    } else if (average >= 40) {
        hours = 3;
    } else {
        hours = 4;
    }

    let weakSubjects = marks.filter(mark => mark < 60).length;

    hours += weakSubjects * 0.5;

    return hours;
}


// Add student form
document.getElementById("studentForm").addEventListener("submit", function(event) {

    event.preventDefault();

    const rollNo = document.getElementById("rollNo").value.trim();
    const name = document.getElementById("studentName").value.trim();
    const attendance = Number(document.getElementById("attendance").value);

    // Check duplicate roll number
    const duplicate = students.some(student => student.rollNo === rollNo);

    if (duplicate) {
        alert("This roll number already exists!");
        return;
    }

    if (rollNo === "" || name === "") {
        alert("Please enter all student details.");
        return;
    }

    // Check attendance
    if (!Number.isFinite(attendance) || attendance < 0 || attendance > 100) {
        alert("Attendance must be between 0 and 100.");
        return;
    }

    // Get subject marks
    let marks = [];

    for (let subject of subjects) {
        let value = document.getElementById(subject.id).value;

        if (value.trim() === "") {
            alert("Please enter all subject marks.");
            return;
        }

        let mark = Number(value);

        if (!Number.isFinite(mark) || mark < 0 || mark > 100) {
            alert("Marks must be between 0 and 100.");
            return;
        }

        marks.push(mark);
    }

    // Calculate total and average
    let total = marks.reduce((sum, mark) => sum + mark, 0);
    let average = total / subjects.length;

    let grade = calculateGrade(average);

    // Check pass or fail
    let hasFailedSubject = marks.some(mark => mark < 40);

    let result;

    if (hasFailedSubject || attendance < 75) {
        result = "FAIL";
    } else {
        result = "PASS";
    }

    // Create student object
    let student = {
        rollNo: rollNo,
        name: name,
        attendance: attendance,
        marks: marks,
        total: total,
        average: average,
        grade: grade,
        result: result
    };

    // Save student
    students.push(student);

    // Update all sections
    showStudentResult(student);
    showAllStudents();
    showClassAnalysis();
    showTopper();
    showSubjectAnalysis();
    showPerformance();
    showStudyRecommendations();
    showGraphs();

    // Clear form
    document.getElementById("studentForm").reset();

});


// Display individual student result
function showStudentResult(student) {

    let resultClass = student.result === "PASS" ? "pass" : "fail";

    let html = `
        <div class="result-card">

            <h3>${student.name}'s Result</h3>

            <p><strong>Roll Number:</strong> ${student.rollNo}</p>
            <p><strong>Attendance:</strong> ${student.attendance}%</p>
            <p><strong>Total Marks:</strong> ${student.total}/500</p>
            <p><strong>Average:</strong> ${student.average.toFixed(2)}%</p>
            <p><strong>Grade:</strong> ${student.grade}</p>

            <p class="${resultClass}">
                Result: ${student.result}
            </p>

            <p><strong>Performance:</strong>
                ${getPerformance(student.average)}
            </p>

            <h3>Subject Marks</h3>
    `;

    subjects.forEach((subject, index) => {
        html += `
            <p>${subject.name}: ${student.marks[index]}/100</p>
        `;
    });

    html += `</div>`;

    document.getElementById("studentResult").innerHTML = html;
}


// Display all students
function showAllStudents() {

    let table = document.getElementById("studentTable");

    table.innerHTML = "";

    students.forEach(student => {

        let resultClass = student.result === "PASS" ? "pass" : "fail";

        let row = `
            <tr>
                <td>${student.rollNo}</td>
                <td>${student.name}</td>
                <td>${student.total}/500</td>
                <td>${student.average.toFixed(2)}%</td>
                <td>${student.grade}</td>
                <td class="${resultClass}">${student.result}</td>
                <td>
                    <button class="delete-btn"
                        data-roll="${encodeURIComponent(student.rollNo)}">
                        Delete
                    </button>
                </td>
            </tr>
        `;

        table.innerHTML += row;
    });

}


// Delete student
document.getElementById("studentTable").addEventListener("click", function(event) {

    if (event.target.classList.contains("delete-btn")) {

        let rollNo = decodeURIComponent(event.target.dataset.roll);

        let confirmDelete = confirm("Do you want to delete this student?");

        if (confirmDelete) {

            students = students.filter(student => student.rollNo !== rollNo);

            document.getElementById("studentResult").innerHTML =
                "<p>Student record deleted or no student selected.</p>";

            showAllStudents();
            showClassAnalysis();
            showTopper();
            showSubjectAnalysis();
            showPerformance();
            showStudyRecommendations();
            showGraphs();
        }
    }

});


// Dashboard and class analysis
function showClassAnalysis() {

    let totalStudents = students.length;

    let passed = students.filter(student => student.result === "PASS").length;
    let failed = totalStudents - passed;

    let classAverage = 0;

    if (totalStudents > 0) {
        let totalAverage = students.reduce(
            (sum, student) => sum + student.average, 0
        );

        classAverage = totalAverage / totalStudents;
    }

    document.getElementById("totalStudents").innerText = totalStudents;
    document.getElementById("classAverage").innerText = classAverage.toFixed(2);
    document.getElementById("passedStudents").innerText = passed;
    document.getElementById("failedStudents").innerText = failed;

}


// Find class topper
function showTopper() {

    let topperDiv = document.getElementById("topper");

    if (students.length === 0) {
        topperDiv.innerHTML = "No student records yet.";
        return;
    }

    let topper = students.reduce((best, current) => {
        return current.average > best.average ? current : best;
    });

    topperDiv.innerHTML = `
        <div class="analysis-item">
            <h3>${topper.name}</h3>
            <p>Roll Number: ${topper.rollNo}</p>
            <p>Average: ${topper.average.toFixed(2)}%</p>
            <p>Grade: ${topper.grade}</p>
        </div>
    `;

}


// Subject performance analysis
function showSubjectAnalysis() {

    let analysisDiv = document.getElementById("subjectAnalysis");

    if (students.length === 0) {
        analysisDiv.innerHTML = "Add students to see subject analysis.";
        return;
    }

    let html = "";

    subjects.forEach((subject, index) => {

        let totalMarks = students.reduce(
            (sum, student) => sum + student.marks[index], 0
        );

        let averageMarks = totalMarks / students.length;

        let message = averageMarks < 60
            ? "Needs more attention"
            : "Good performance";

        html += `
            <div class="analysis-item">
                <strong>${subject.name}</strong>
                <p>Class Average: ${averageMarks.toFixed(2)}/100</p>
                <p>${message}</p>
            </div>
        `;

    });

    analysisDiv.innerHTML = html;

}


// Performance categories
function showPerformance() {

    let good = students.filter(student => student.average >= 80);
    let average = students.filter(
        student => student.average >= 50 && student.average < 80
    );
    let improvement = students.filter(student => student.average < 50);

    document.getElementById("performanceAnalysis").innerHTML = `
        <div class="analysis-item">
            <h3>Good Performers: ${good.length}</h3>
            <p>${good.map(student => student.name).join(", ") || "None"}</p>
        </div>

        <div class="analysis-item">
            <h3>Average Students: ${average.length}</h3>
            <p>${average.map(student => student.name).join(", ") || "None"}</p>
        </div>

        <div class="analysis-item">
            <h3>Needs Improvement: ${improvement.length}</h3>
            <p>${improvement.map(student => student.name).join(", ") || "None"}</p>
        </div>
    `;

}


// Study recommendations
function showStudyRecommendations() {

    let recommendationDiv = document.getElementById("studyRecommendation");

    if (students.length === 0) {
        recommendationDiv.innerHTML = "Add students to see study recommendations.";
        return;
    }

    let html = "";

    students.forEach(student => {

        let hours = getStudyHours(student.marks);

        let weakSubjects = [];

        student.marks.forEach((mark, index) => {
            if (mark < 60) {
                weakSubjects.push(subjects[index].name);
            }
        });

        html += `
            <div class="analysis-item">
                <h3>${student.name}</h3>
                <p>Recommended Study Time: ${hours} hours daily</p>
                <p>Subjects to Improve:
                    ${weakSubjects.join(", ") || "None"}
                </p>
            </div>
        `;

    });

    recommendationDiv.innerHTML = html;

}


// Interactive graphs
function showGraphs() {

    // Remove old graphs before creating new ones
    if (subjectChart) subjectChart.destroy();
    if (resultChart) resultChart.destroy();
    if (studentChart) studentChart.destroy();

    // Calculate subject averages
    let subjectAverages = subjects.map((subject, index) => {

        if (students.length === 0) return 0;

        let total = students.reduce(
            (sum, student) => sum + student.marks[index], 0
        );

        return Number((total / students.length).toFixed(2));
    });


    // Calculate pass and fail numbers
    let passed = students.filter(student => student.result === "PASS").length;
    let failed = students.length - passed;


    // Graph 1: Subject Average
    subjectChart = new Chart(document.getElementById("subjectChart"), {

        type: "bar",

        data: {
            labels: subjects.map(subject => subject.name),

            datasets: [{
                label: "Average Marks",
                data: subjectAverages,
                backgroundColor: "#4b9cd3",
                borderRadius: 6
            }]
        },

        options: {
            responsive: true,

            scales: {
                y: {
                    beginAtZero: true,
                    max: 100
                }
            }
        }

    });


    // Graph 2: Pass and Fail
    resultChart = new Chart(document.getElementById("resultChart"), {

        type: "doughnut",

        data: {
            labels: ["Passed", "Failed"],

            datasets: [{
                data: [passed, failed],
                backgroundColor: ["#28a745", "#dc3545"]
            }]
        },

        options: {
            responsive: true
        }

    });


    // Graph 3: Student Average Comparison
    studentChart = new Chart(document.getElementById("studentChart"), {

        type: "bar",

        data: {
            labels: students.map(
                student => student.name + " (" + student.rollNo + ")"
            ),

            datasets: [{
                label: "Student Average",
                data: students.map(student => student.average.toFixed(2)),
                backgroundColor: "#e5a33d",
                borderRadius: 6
            }]
        },

        options: {
            responsive: true,

            scales: {
                y: {
                    beginAtZero: true,
                    max: 100
                }
            }
        }

    });

}


// Show empty dashboard when website first opens
showClassAnalysis();
showTopper();
showSubjectAnalysis();
showPerformance();
showStudyRecommendations();
showGraphs();
