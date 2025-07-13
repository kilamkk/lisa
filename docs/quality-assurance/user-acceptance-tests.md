# User acceptance tests

## Old user acceptance tests

Based on the [issue #10](https://gitlab.pg.innopolis.university/addonmine/LISA/-/work_items/10)

### UAT 1: Main Layout Responsiveness
**Objective:** Verify the sidebar and grid adapt to screen sizes.  
**Steps:**  
1. Open the dashboard on:  
   - Desktop (≥1200px width)  
   - Tablet (768px width)  
   - Mobile (375px width)  
2. Toggle the sidebar collapse/expand button.  
3. Check if all components (grid, buttons, menus) resize without overflow.  
**Expected Result:**  
- Sidebar is collapsible on mobile/tablet, expands on desktop  
- No UI elements are cut off or require horizontal scrolling  
- Grid reflows content vertically on small screens  
**AC Covered:** AC 1 (Main Layout)  

### UAT 2: Responsive Management Sections  
**Objective:** Ensure admin sections are usable on touch devices.  
**Steps:**  
1. Log in as an admin.  
2. Navigate to each management section (e.g., "Agent Config," "User Roles").  
3. Test on mobile (375px width):  
   - Tap interactive elements (buttons, dropdowns)  
   - Scroll vertically (if needed)  
**Expected Result:**  
- No horizontal scrolling on any section  
- Buttons/forms are touch-friendly (min 48×48px tap targets)  
- Tables/cards stack vertically on small screens  
**AC Covered:** AC 2 (Responsive Management)  

### UAT 3: Role-Based Access Control  
**Objective:** Validate permissions for different roles.  
**Steps:**  
1. Log in as:  
   - Admin: Check visibility of all sections (e.g., "Admin Tools," "Audit Logs")  
   - Regular User: Verify only permitted sections (e.g., "My Activity") appear  
   - Guest: Confirm access is denied (redirect to login)  
2. Attempt to manually access admin-only URLs (e.g., `/admin/agents`)  
**Expected Result:**  
- Admin sees all sections  
- Regular User sees limited options (no admin tools)  
- Guest cannot bypass login  
**AC Covered:** AC 3 (Role-Based Access)  

## New user acceptance tests

### UAT 1: Start/Stop Trainee Agents ([Issue #16](https://gitlab.pg.innopolis.university/addonmine/LISA/-/work_items/16))
**User Story:**  
As a Trainee,  
I want to restart my agent from the UI when stuck,  
So that I can resume work without admin help.  

**Acceptance Criteria:**  
- "Start/Stop" buttons respond within 2 seconds  
- Status toast confirms action ("Agent stopped successfully")  
- Errors show recovery instructions  

**Technical Implementation:**  
`POST /agents/{id}/start|stop` API with UI buttons  

**Test Steps:**  
1. Navigate to Agent Management section  
2. Click "Stop" button on a running agent  
3. Verify:  
   - Immediate visual feedback (button state change)  
   - Confirmation toast appears within 2 seconds  
4. Click "Start" button  
5. Verify:  
   - Agent status updates in UI  
   - System logs reflect state change  

---

### UAT 2: Windows Support for Trainees ([Issue #19](https://gitlab.pg.innopolis.university/addonmine/LISA/-/issues/19))  
**User Story:**  
As a Windows User,  
I want to run the training agent on my PC,  
So that I don't need Linux for the course.  

**Acceptance Criteria:**  
- Installer works on Windows 10/11 (no admin rights needed)  
- Agent integrates with Windows Task Scheduler  
- Logs appear in `C:\Users\[name]\.lisa\logs`  

**Technical Implementation:**  
PE executable with Windows service hooks  

**Test Steps:**  
1. Run installer as standard user (non-admin)  
2. Verify:  
   - Installation completes successfully  
   - Agent appears in Task Scheduler  
3. Launch agent from system tray  
4. Verify:  
   - Logs are created in expected location  
   - Agent responds to basic commands  
5. Test automatic startup after reboot  