# Real Data Quick Start Guide

This guide shows you how to quickly switch from mock data to real database data.

## ✅ What's Already Done

1. **Database Models** - Already exist in `database/models.py`
2. **Database Service** - Created in `services/database_service.py`
3. **Task Agent Updated** - Now uses database with fallback to mock data

## 🚀 Quick Start (3 Steps)

### Step 1: Populate Database with Sample Data

```bash
cd backend
python scripts/populate_sample_data.py
```

This will create:
- ✅ Sample tasks
- ✅ Sample projects  
- ✅ Sample contractors
- ✅ Sample permits

### Step 2: Restart Backend

```bash
python start.py
```

The Task Agent will now automatically use real data from the database!

### Step 3: Test It

1. Start frontend: `cd gui && npm run dev`
2. Go to **Tasks** page
3. You should see real tasks from the database!

## 📊 How It Works

### Automatic Fallback

The agents are designed to:
1. **Try database first** - Query real data
2. **Fallback to mock** - If database is empty or error occurs
3. **No errors shown** - Seamless experience

### Task Agent Example

The Task Agent (`task_agent.py`) now:
- ✅ Reads tasks from database
- ✅ Creates new tasks in database
- ✅ Updates tasks in database
- ✅ Falls back to mock data if needed

## 🔧 Adding Your Own Data

### Option 1: Use the Script

Edit `scripts/populate_sample_data.py` and add your data:

```python
tasks = [
    {
        "task_id": "my_task_001",
        "title": "My Custom Task",
        "description": "Task description",
        "status": "pending",
        "priority": "high",
        "due_date": datetime.now() + timedelta(days=7),
        "assigned_to": "Team Name",
        "progress": 0.0,
        "project_id": "project_001"
    }
]
```

### Option 2: Use API Endpoints

Create tasks via API:

```bash
curl -X POST http://localhost:8001/api/tasks/create \
  -H "Content-Type: application/json" \
  -d '{
    "title": "New Task",
    "description": "Task description",
    "priority": "high",
    "due_date": "2024-02-01",
    "assigned_to": "Team Name"
  }'
```

### Option 3: Direct Database Access

Use SQLite browser or command line:

```bash
sqlite3 maba.db
```

## 📝 Updating Other Agents

### Project Agent

Update `project_agent.py` similar to Task Agent:

```python
from services.database_service import get_db_service

self.db_service = get_db_service()

def get_projects(self):
    projects = self.db_service.get_projects()
    if projects:
        return self.create_response(True, projects)
    # Fallback to mock...
```

### Regulatory Agent

Update `regulatory_agent.py` to use database:

```python
def get_permits(self):
    permits = self.db_service.get_permits()
    if permits:
        return self.create_response(True, permits)
    # Fallback to mock...
```

## 🎯 Next Steps

1. **Populate database** with your real data
2. **Update other agents** to use database (optional)
3. **Add more data** as you use the system
4. **Monitor database** to see data grow

## 🔍 Verify It's Working

### Check Database

```bash
sqlite3 backend/maba.db
.tables
SELECT * FROM tasks;
```

### Check Logs

When backend starts, you should see:
- No errors about database
- Tasks loading from database

### Check Frontend

- Tasks page shows real data
- Creating tasks saves to database
- Updates persist

## 🛠️ Troubleshooting

### Issue: "No tasks showing"

**Solution:**
1. Run populate script: `python scripts/populate_sample_data.py`
2. Restart backend
3. Check database: `sqlite3 maba.db "SELECT * FROM tasks;"`

### Issue: "Database locked"

**Solution:**
- Close any other connections to database
- Restart backend

### Issue: "Want to use mock data again"

**Solution:**
- Set `self.use_real_data = False` in agent `__init__` method
- Or delete/rename `maba.db` file

## ✅ Success Checklist

- [ ] Database populated with sample data
- [ ] Backend restarted
- [ ] Tasks page shows real data
- [ ] Can create new tasks
- [ ] Tasks persist after restart

---

**You're now using real data!** 🎉

The Task Agent is fully connected to the database. Other agents can be updated similarly.

