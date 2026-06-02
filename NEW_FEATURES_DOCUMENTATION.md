# New Features Documentation

## 🆕 Features Added

### 1. User Profile & Activity Details
### 2. Agricultural Officer District Report Submission

---

## 📊 Feature 1: User Profile & Activity Details

### Overview
All users (Farmers, Officers, and Admins) can now view their complete profile and all activities they've performed in the system.

### API Endpoint
```
GET /api/user/profile
Authorization: Bearer <token>
```

### Response Data
```json
{
  "user": {
    "id": 1,
    "first_name": "Rebecca",
    "last_name": "HIMBAZWA",
    "full_name": "Rebecca HIMBAZWA",
    "email": "rebecca@gmail.com",
    "phone_number": "+250 788 123 456",
    "nid": "1 1234 5 6789012 3 45",
    "role": "farmer",
    "province": "Southern Province",
    "district": "Huye",
    "sector": "Tumba",
    "cell": "Karubanda",
    "village": "Tumba",
    "created_at": "2026-01-15",
    "is_active": true
  },
  "statistics": {
    "total_predictions": 45,
    "healthy_count": 20,
    "diseased_count": 25
  },
  "recent_predictions": [
    {
      "id": 123,
      "predicted_class": "Tomato___Early_blight",
      "confidence": 87.5,
      "is_healthy": false,
      "image_name": "leaf_photo.jpg",
      "created_at": "2026-05-25 14:30:00"
    }
  ],
  "disease_distribution": [
    {
      "predicted_class": "Tomato___Early_blight",
      "count": 15
    },
    {
      "predicted_class": "Tomato___healthy",
      "count": 20
    }
  ]
}
```

### Frontend Implementation

**Add to Navigation Menu:**
```jsx
// In Farmer/Officer/Admin Portal
<MenuItem onClick={() => navigate('/profile')}>
  👤 My Profile
</MenuItem>
```

**Profile Page Component:**
```jsx
const ProfilePage = () => {
  const [profile, setProfile] = useState(null);
  
  useEffect(() => {
    fetch('/api/user/profile', {
      headers: { Authorization: `Bearer ${token}` }
    })
    .then(res => res.json())
    .then(setProfile);
  }, []);
  
  return (
    <div>
      <h2>My Profile</h2>
      
      {/* Personal Information */}
      <Card>
        <h3>Personal Information</h3>
        <p>Name: {profile.user.full_name}</p>
        <p>Email: {profile.user.email}</p>
        <p>Phone: {profile.user.phone_number}</p>
        <p>NID: {profile.user.nid}</p>
        <p>Location: {profile.user.village}, {profile.user.sector}, {profile.user.district}</p>
        <p>Member Since: {profile.user.created_at}</p>
      </Card>
      
      {/* Activity Statistics */}
      <Card>
        <h3>My Activity</h3>
        <p>Total Predictions: {profile.statistics.total_predictions}</p>
        <p>Healthy Cases: {profile.statistics.healthy_count}</p>
        <p>Diseased Cases: {profile.statistics.diseased_count}</p>
      </Card>
      
      {/* Recent Predictions */}
      <Card>
        <h3>Recent Predictions</h3>
        {profile.recent_predictions.map(pred => (
          <div key={pred.id}>
            <p>{pred.predicted_class} - {pred.confidence}%</p>
            <p>{pred.created_at}</p>
          </div>
        ))}
      </Card>
      
      {/* Disease Distribution Chart */}
      <Card>
        <h3>Disease Distribution</h3>
        {profile.disease_distribution.map(disease => (
          <div key={disease.predicted_class}>
            <p>{disease.predicted_class}: {disease.count}</p>
            <ProgressBar value={disease.count} max={profile.statistics.total_predictions} />
          </div>
        ))}
      </Card>
    </div>
  );
};
```

---

## 📝 Feature 2: Agricultural Officer District Report Submission

### Overview
Agricultural Officers can now submit formal reports to the district about tomato disease status in their sector. Reports include statistics and observations.

### Database Table
```sql
CREATE TABLE district_reports (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    officer_id      INT NOT NULL,
    report_title    VARCHAR(255) NOT NULL,
    report_content  TEXT NOT NULL,
    report_period   VARCHAR(100),
    total_farmers   INT DEFAULT 0,
    total_predictions INT DEFAULT 0,
    diseased_cases  INT DEFAULT 0,
    healthy_cases   INT DEFAULT 0,
    status          ENUM('draft', 'submitted') DEFAULT 'submitted',
    submitted_at    DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (officer_id) REFERENCES users(id) ON DELETE CASCADE
);
```

### API Endpoints

#### 1. Get All Reports
```
GET /api/officer/reports
Authorization: Bearer <token>
Role: agri_officer, admin
```

**Response:**
```json
[
  {
    "id": 1,
    "officer_id": 5,
    "report_title": "Monthly Tomato Disease Report - May 2026",
    "report_content": "This month we observed...",
    "report_period": "Monthly",
    "total_farmers": 45,
    "total_predictions": 230,
    "diseased_cases": 120,
    "healthy_cases": 110,
    "status": "submitted",
    "submitted_at": "2026-05-25 16:00:00"
  }
]
```

#### 2. Submit New Report
```
POST /api/officer/reports
Authorization: Bearer <token>
Role: agri_officer
Content-Type: application/json

{
  "report_title": "Monthly Tomato Disease Report - May 2026",
  "report_content": "During the month of May 2026, we observed the following trends in tomato disease patterns across Tumba sector...",
  "report_period": "Monthly"
}
```

**Response:**
```json
{
  "message": "Report submitted successfully",
  "report_id": 1
}
```

**Note:** Statistics (total_farmers, total_predictions, etc.) are automatically calculated based on the officer's sector.

#### 3. Delete Report
```
DELETE /api/officer/reports/<report_id>
Authorization: Bearer <token>
Role: agri_officer, admin
```

### Frontend Implementation

**Add to Officer Portal Navigation:**
```jsx
<MenuItem onClick={() => navigate('/reports')}>
  📄 District Reports
</MenuItem>
```

**Reports Page Component:**
```jsx
const ReportsPage = () => {
  const [reports, setReports] = useState([]);
  const [showForm, setShowForm] = useState(false);
  const [formData, setFormData] = useState({
    report_title: '',
    report_content: '',
    report_period: 'Monthly'
  });
  
  useEffect(() => {
    loadReports();
  }, []);
  
  const loadReports = () => {
    fetch('/api/officer/reports', {
      headers: { Authorization: `Bearer ${token}` }
    })
    .then(res => res.json())
    .then(setReports);
  };
  
  const submitReport = async () => {
    await fetch('/api/officer/reports', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${token}`
      },
      body: JSON.stringify(formData)
    });
    
    setShowForm(false);
    loadReports();
    alert('Report submitted successfully!');
  };
  
  const deleteReport = async (id) => {
    if (confirm('Delete this report?')) {
      await fetch(`/api/officer/reports/${id}`, {
        method: 'DELETE',
        headers: { Authorization: `Bearer ${token}` }
      });
      loadReports();
    }
  };
  
  return (
    <div>
      <h2>District Reports</h2>
      
      <Button onClick={() => setShowForm(true)}>
        + Submit New Report
      </Button>
      
      {showForm && (
        <Modal>
          <h3>Submit District Report</h3>
          
          <Input
            label="Report Title"
            value={formData.report_title}
            onChange={val => setFormData({...formData, report_title: val})}
            placeholder="e.g., Monthly Tomato Disease Report - May 2026"
          />
          
          <Select
            label="Report Period"
            value={formData.report_period}
            onChange={val => setFormData({...formData, report_period: val})}
          >
            <option>Weekly</option>
            <option>Monthly</option>
            <option>Quarterly</option>
            <option>Annual</option>
          </Select>
          
          <Textarea
            label="Report Content"
            value={formData.report_content}
            onChange={val => setFormData({...formData, report_content: val})}
            placeholder="Describe disease trends, observations, and recommendations..."
            rows={10}
          />
          
          <Button onClick={submitReport}>Submit Report</Button>
          <Button onClick={() => setShowForm(false)}>Cancel</Button>
        </Modal>
      )}
      
      {/* Reports List */}
      <div>
        {reports.map(report => (
          <Card key={report.id}>
            <h3>{report.report_title}</h3>
            <p>Period: {report.report_period}</p>
            <p>Submitted: {report.submitted_at}</p>
            
            <div>
              <strong>Statistics:</strong>
              <p>Total Farmers: {report.total_farmers}</p>
              <p>Total Predictions: {report.total_predictions}</p>
              <p>Diseased Cases: {report.diseased_cases}</p>
              <p>Healthy Cases: {report.healthy_cases}</p>
            </div>
            
            <div>
              <strong>Report Content:</strong>
              <p>{report.report_content}</p>
            </div>
            
            <Button onClick={() => deleteReport(report.id)}>
              Delete
            </Button>
          </Card>
        ))}
      </div>
    </div>
  );
};
```

---

## 🔄 Updated Use Case Diagram

### New Use Cases to Add:

**Farmer:**
- View My Profile
- View My Activity Statistics

**Agricultural Officer:**
- View My Profile
- Submit District Report
- View Submitted Reports
- Delete Report

**District IT Admin:**
- View My Profile
- View All District Reports (from all officers)

---

## 📊 Updated Activity Diagrams

### Activity Diagram 4: View User Profile

```
START
↓
[User clicks "My Profile" in navigation]
↓
[System loads user profile data]
↓
[Display Personal Information]
- Name, Email, Phone, NID
- Location details
- Account creation date
↓
[Display Activity Statistics]
- Total predictions
- Healthy vs Diseased count
↓
[Display Recent Predictions]
- Last 10 predictions with details
↓
[Display Disease Distribution Chart]
- Breakdown by disease type
↓
<Decision: Edit Profile?>
  → YES → [Navigate to Edit Profile form]
  → NO → [Return to dashboard]
↓
END
```

### Activity Diagram 5: Submit District Report (Officer)

```
START
↓
[Officer clicks "District Reports"]
↓
[System displays list of submitted reports]
↓
[Officer clicks "+ Submit New Report"]
↓
[Report form opens]
↓
[Officer fills in:]
- Report Title
- Report Period (Weekly/Monthly/Quarterly)
- Report Content (observations, trends, recommendations)
↓
[Officer clicks "Submit Report"]
↓
[System validates input]
↓
<Decision: Valid?>
  → NO → [Show error message] → (Loop back to form)
  → YES → [System calculates statistics for officer's sector]
          - Count farmers in sector
          - Count predictions from sector
          - Count diseased vs healthy cases
          ↓
          [Save report to database]
          ↓
          [Show success message]
          ↓
          [Refresh reports list]
          ↓
          <Decision: View Report?>
            → YES → [Display full report with statistics]
            → NO → [Return to reports list]
↓
END
```

---

## 🗄️ Database Updates

Run these SQL commands to add the new table:

```sql
CREATE TABLE IF NOT EXISTS district_reports (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    officer_id      INT NOT NULL,
    report_title    VARCHAR(255) NOT NULL,
    report_content  TEXT NOT NULL,
    report_period   VARCHAR(100),
    total_farmers   INT DEFAULT 0,
    total_predictions INT DEFAULT 0,
    diseased_cases  INT DEFAULT 0,
    healthy_cases   INT DEFAULT 0,
    status          ENUM('draft', 'submitted') DEFAULT 'submitted',
    submitted_at    DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (officer_id) REFERENCES users(id) ON DELETE CASCADE
);
```

---

## ✅ Testing Checklist

### User Profile Feature:
- [ ] Farmer can view their profile
- [ ] Officer can view their profile
- [ ] Admin can view their profile
- [ ] Profile shows correct personal information
- [ ] Statistics are calculated correctly
- [ ] Recent predictions are displayed
- [ ] Disease distribution chart shows correct data

### District Report Feature:
- [ ] Officer can submit a new report
- [ ] Statistics are auto-calculated for officer's sector
- [ ] Officer can view all their submitted reports
- [ ] Officer can delete their own reports
- [ ] Admin can view all reports from all officers
- [ ] Admin can delete any report
- [ ] Report content is saved correctly

---

## 📝 For Your Documentation

### Chapter 4 - Add These Sections:

**4.3.8 User Profile Screen**
"The User Profile screen displays comprehensive information about the logged-in user, including personal details, location information, and activity statistics. All users (Farmers, Officers, and Admins) can access their profile through the navigation menu. The profile shows total predictions made, breakdown of healthy vs diseased cases, recent prediction history, and a disease distribution chart."

**4.3.9 District Reports Screen (Agricultural Officer)**
"The District Reports screen allows Agricultural Officers to submit formal reports to the district administration. Officers can create reports documenting disease trends, observations, and recommendations for their assigned sector. The system automatically calculates and includes statistics such as total farmers, total predictions, and disease case counts for the officer's sector. Officers can view all their submitted reports and delete reports if needed. District IT Admins can view reports from all officers across all sectors."

---

**Status:** ✅ Backend implemented  
**Next Step:** Implement frontend components  
**Database:** Auto-created on next backend restart
