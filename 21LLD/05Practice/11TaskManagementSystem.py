"""
Task Management system helps you manage tasks for multiple users.

Primary Goal:
- Create, update, delete task
- Title, description, Assignee, status
- subtask feature
- Due date, Task priority
- Task history feature
- Status handling [Rule based]
- Labels
- Comments
- Task filtering based on status, priority, assignee
- Task belonging to task_list (project)

class Design

User
- Id
- name

TaskStatus
- status
- mark_open
- mark_inprogress
- mark_done
- mark_blocked

OpenStatus
InProgressStatus
DoneStatus
BlockedStatus

TaskPriority
- LOW
- MEDIUM
- HIGH
- CRTITICAL

TaskChangeTypeEnum
- CREATED
- ASSIGNEEUPDATE
- STATUSUPDATE
- TITLEUPDATE

SingleTaskHistory
- User
- taskid
- change_time
- Change_type
- Builder

Label
- label_name

Comment
- ID
- Commenter[User]
- Comment description
- parent_task_id

Task
- Id
- title
- description
- Assignee (User)
- update_assignee
- TaskStatus
- status
- mark_open()
- mark_inprogress()
- mark_done()
- mark_blocked()
- TaskPriority (Enum)
- CreatedDate
- LastUpdatedDate
- CompletedDate
- DueDate
- isDeleted?
- DeletedDate?
- subtasks [Task_id]
- parent_task (TaskId)
- TaskHistory [SingleTaskHistory]
- Labels [Label]
- Comments [Comment]
- Builder

TaskList
- id
- title
- description
- Onwer
- MemberList
- tasks [Task]
- Created

TaskManager
- task_lists [tasklist]
- Create_task
- mark_open()
- mark_inprogress()
- mark_done()
- mark_blocked()
- Update_assignee()
- delete_task
"""

