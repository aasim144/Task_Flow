// TaskFlow AI Chat - Main JavaScript

const API_KEY = "sk-fcbef655f9054bae9092f3bb1081fd74";

let chatMessages = [];
let generatedTasks = [];
let taskGenerationCount = {};

// Initialize AI chat
document.addEventListener('DOMContentLoaded', () => {
    initializeAIChat();
});

function initializeAIChat() {
    const chatInput = document.getElementById('aiChatInput');
    const sendBtn = document.getElementById('aiSendBtn');
    const chatMessages = document.getElementById('aiChatMessages');

    if (chatInput && sendBtn) {
        sendBtn.addEventListener('click', sendMessage);
        chatInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') sendMessage();
        });
    }
}

// Open AI Chat Panel
function openAIChat() {
    const panel = document.getElementById('aiChatPanel');
    if (panel) {
        panel.classList.remove('hidden');
        panel.classList.add('show');
        const input = document.getElementById('aiChatInput');
        if (input) input.focus();
    }
}

// Close AI Chat Panel
function closeAIChat() {
    const panel = document.getElementById('aiChatPanel');
    if (panel) {
        panel.classList.remove('show');
        panel.classList.add('hidden');
    }
}

// Toggle AI Chat Panel
function toggleAIChat() {
    const panel = document.getElementById('aiChatPanel');
    if (panel) {
        if (panel.classList.contains('hidden')) {
            openAIChat();
        } else {
            closeAIChat();
        }
    }
}

// Send message to AI
async function sendMessage() {
    const input = document.getElementById('aiChatInput');
    const messagesContainer = document.getElementById('aiChatMessages');

    if (!input || !input.value.trim()) return;

    const userMessage = input.value.trim();
    input.value = '';

    // Add user message to chat
    addMessage('user', userMessage);

    // Show loading indicator
    showTypingIndicator();

    try {
        // Add realistic AI delay (3-5 seconds for "thinking" effect)
        await delay(getRandomDelay());
        
        const response = await sendToAI(userMessage);
        hideTypingIndicator();
        
        // Create message element for typewriter effect
        await addMessageWithTypewriter('ai', response);
    } catch (error) {
        hideTypingIndicator();
        addMessage('ai', 'Sorry, I encountered an error. Please try again.');
        console.error('AI Error:', error);
    }
}

// Get random delay between 3000ms and 5000ms for realistic AI typing effect
function getRandomDelay() {
    return Math.floor(Math.random() * 2000) + 3000; // 3000-5000ms
}

// Delay helper function
function delay(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
}

// Typewriter effect for AI responses
async function addMessageWithTypewriter(role, content) {
    const container = document.getElementById('aiChatMessages');
    if (!container) return;

    // Create message wrapper
    const messageDiv = document.createElement('div');
    messageDiv.className = `chat-message ${role}`;
    
    // Avatar
    const avatar = document.createElement('div');
    avatar.className = 'message-avatar';
    avatar.textContent = role === 'user' ? '👤' : '🤖';
    
    // Content wrapper
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    
    // Typewriter container for AI
    if (role === 'ai') {
        contentDiv.style.minHeight = '50px';
        contentDiv.style.whiteSpace = 'pre-wrap';
        contentDiv.style.wordBreak = 'break-word';
    }
    
    messageDiv.appendChild(avatar);
    messageDiv.appendChild(contentDiv);
    container.appendChild(messageDiv);
    
    // Scroll to bottom
    container.scrollTop = container.scrollHeight;
    
    // Typewriter effect
    if (role === 'ai') {
        let displayedText = '';
        
        for (let i = 0; i < content.length; i++) {
            const char = content[i];
            displayedText += char;
            contentDiv.textContent = displayedText;
            
            // Scroll to bottom
            container.scrollTop = container.scrollHeight;
            
            // Variable typing speed for natural effect
            let typingSpeed = 15;
            if (char === '.' || char === '!' || char === '?') {
                typingSpeed = 80; // Pause at sentence ends
            } else if (char === ',' || char === ';') {
                typingSpeed = 40; // Pause at commas
            } else if (char === '\n') {
                typingSpeed = 200; // Pause at new lines
            }
            
            await delay(typingSpeed);
        }
    } else {
        contentDiv.textContent = content;
    }
    
    return messageDiv;
}

// Send message to DeepSeek AI API
async function sendToAI(message) {
    const projectTitle = document.getElementById('taskTitle')?.textContent || 'Project';
    const projectId = window.PROJECT_ID || 0;

    // Check if user wants to create tasks
    if (isTaskCreationRequest(message)) {
        return await handleTaskCreation(message, projectTitle, projectId);
    }

    // Check if user is asking about project info
    if (isProjectInfoRequest(message)) {
        return await handleProjectInfo(message, projectTitle);
    }

    // Check if user wants suggestions or solutions
    if (isSuggestionRequest(message)) {
        return await handleSuggestions(message, projectTitle);
    }

    // General AI chat
    return await generalAIChat(message, projectTitle);
}

// Check if message is about task creation
function isTaskCreationRequest(message) {
    const taskKeywords = [
        'create task', 'create tasks', 'add task', 'add tasks',
        'generate task', 'generate tasks', 'make task', 'make tasks',
        'new task', 'new tasks', 'ai create', 'ai generate',
        'suggest tasks', 'recommend tasks', 'plan tasks'
    ];
    return taskKeywords.some(keyword => message.toLowerCase().includes(keyword));
}

// Check if message is asking about project info
function isProjectInfoRequest(message) {
    const infoKeywords = [
        'what is', 'what\'s', 'about this', 'tell me about',
        'explain', 'help me understand', 'info', 'information',
        'problems', 'issues', 'challenges', 'solutions'
    ];
    return infoKeywords.some(keyword => message.toLowerCase().includes(keyword));
}

// Check if message is asking for suggestions
function isSuggestionRequest(message) {
    const suggestKeywords = [
        'suggest', 'recommend', 'idea', 'ideas', 'how to',
        'ways to', 'tips', 'best practices', 'approach',
        'strategy', 'improve', 'optimize'
    ];
    return suggestKeywords.some(keyword => message.toLowerCase().includes(keyword));
}

// Handle task creation request
async function handleTaskCreation(message, projectTitle, projectId) {
    // Initialize task count for this project if not exists
    if (!taskGenerationCount[projectId]) {
        taskGenerationCount[projectId] = 0;
    }

    taskGenerationCount[projectId]++;
    const generationIndex = taskGenerationCount[projectId];

    // Get varied tasks based on project title and generation index
    const tasks = await generateVariedTasks(projectTitle, generationIndex);
    generatedTasks = tasks;

    // Display generated tasks
    displayGeneratedTasks(tasks);

    // Format response
    let response = `I've generated **${tasks.length} tasks** for "${projectTitle}" (Set #${generationIndex}):\n\n`;
    tasks.forEach((task, index) => {
        response += `${index + 1}. ${task.title}`;
        if (task.priority) {
            response += ` [${task.priority}]`;
        }
        response += '\n';
    });

    response += '\n💡 Drag these tasks to any column, or click "+ Add a card" to add them manually.';

    return response;
}

// Generate varied tasks based on project title and generation index
async function generateVariedTasks(projectTitle, generationIndex) {
    try {
        const response = await fetch('/ai/generate-tasks', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                title: projectTitle,
                generation_index: generationIndex
            })
        });

        if (response.ok) {
            const data = await response.json();
            return data.tasks || [];
        }
    } catch (error) {
        console.error('Error generating tasks:', error);
    }

    // Fallback: generate tasks locally
    return generateLocalTasks(projectTitle, generationIndex);
}

// Generate tasks locally as fallback
function generateLocalTasks(projectTitle, generationIndex) {
    const tasks = [];
    const titleLower = projectTitle.toLowerCase();

    // Different task templates based on generation index
    const taskTemplates = {
        1: [ // First generation - Planning phase
            { title: `Define requirements for ${projectTitle}`, priority: 'High' },
            { title: `Create project roadmap and timeline`, priority: 'High' },
            { title: `Identify key stakeholders and team members`, priority: 'Medium' },
            { title: `Set up project infrastructure and tools`, priority: 'Medium' },
            { title: `Establish communication channels`, priority: 'Low' }
        ],
        2: [ // Second generation - Design phase
            { title: `Design architecture and system layout`, priority: 'High' },
            { title: `Create wireframes and prototypes`, priority: 'High' },
            { title: `Define data models and schemas`, priority: 'Medium' },
            { title: `Plan user experience flow`, priority: 'Medium' },
            { title: `Document design specifications`, priority: 'Low' }
        ],
        3: [ // Third generation - Development phase
            { title: `Implement core features`, priority: 'High' },
            { title: `Develop user interface components`, priority: 'High' },
            { title: `Set up database and APIs`, priority: 'Medium' },
            { title: `Implement authentication system`, priority: 'Medium' },
            { title: `Write unit tests`, priority: 'Low' }
        ],
        default: [ // Subsequent generations - Iteration
            { title: `Refine and optimize existing features`, priority: 'Medium' },
            { title: `Address technical debt`, priority: 'Medium' },
            { title: `Improve performance and scalability`, priority: 'Medium' },
            { title: `Add documentation`, priority: 'Low' },
            { title: `Prepare for next iteration`, priority: 'Low' }
        ]
    };

    // Project-specific tasks based on keywords
    const projectTypeTasks = {
        'event': [
            { title: `Plan event schedule and agenda`, priority: 'High' },
            { title: `Book venue and confirm arrangements`, priority: 'High' },
            { title: `Send invitations and track RSVPs`, priority: 'Medium' },
            { title: `Arrange catering and supplies`, priority: 'Medium' },
            { title: `Create event marketing materials`, priority: 'Low' }
        ],
        'college': [
            { title: `Review curriculum and course materials`, priority: 'High' },
            { title: `Schedule classes and exams`, priority: 'High' },
            { title: `Enroll students and manage records`, priority: 'Medium' },
            { title: `Coordinate with faculty`, priority: 'Medium' },
            { title: `Prepare semester reports`, priority: 'Low' }
        ],
        'management': [
            { title: `Define roles and responsibilities`, priority: 'High' },
            { title: `Allocate resources and budget`, priority: 'High' },
            { title: `Set up tracking and reporting`, priority: 'Medium' },
            { title: `Conduct team meetings`, priority: 'Medium' },
            { title: `Review project metrics`, priority: 'Low' }
        ],
        'website': [
            { title: `Design website layout and structure`, priority: 'High' },
            { title: `Develop frontend components`, priority: 'High' },
            { title: `Implement backend functionality`, priority: 'Medium' },
            { title: `Test across browsers and devices`, priority: 'Medium' },
            { title: `Deploy to production`, priority: 'Low' }
        ],
        'app': [
            { title: `Define app features and functionality`, priority: 'High' },
            { title: `Design UI/UX for mobile`, priority: 'High' },
            { title: `Implement core app logic`, priority: 'Medium' },
            { title: `Integrate with APIs`, priority: 'Medium' },
            { title: `Test on multiple devices`, priority: 'Low' }
        ]
    };

    // Select tasks based on project type
    let selectedTasks = taskTemplates[generationIndex] || taskTemplates['default'];

    // Check for project type keywords
    for (const [keyword, typeTasks] of Object.entries(projectTypeTasks)) {
        if (titleLower.includes(keyword)) {
            selectedTasks = typeTasks;
            break;
        }
    }

    return selectedTasks;
}

// Display generated tasks in the AI panel
function displayGeneratedTasks(tasks) {
    const taskList = document.getElementById('aiGeneratedTasks');
    if (!taskList) return;

    taskList.innerHTML = '';

    tasks.forEach((task, index) => {
        const taskItem = document.createElement('div');
        taskItem.className = 'ai-task-item';
        taskItem.draggable = true;
        taskItem.dataset.taskIndex = index;
        taskItem.dataset.taskTitle = task.title;
        taskItem.dataset.priority = task.priority || 'Medium';

        taskItem.innerHTML = `
            <div class="task-priority-badge ${(task.priority || 'Medium').toLowerCase()}">${task.priority || 'Medium'}</div>
            <span class="task-title">${task.title}</span>
            <span class="drag-handle">⋮⋮</span>
        `;

        // Add drag events
        taskItem.addEventListener('dragstart', handleTaskDragStart);
        taskItem.addEventListener('dragend', handleTaskDragEnd);

        taskList.appendChild(taskItem);
    });

    // Show the task section
    const taskSection = document.getElementById('aiTasksSection');
    if (taskSection) {
        taskSection.style.display = 'block';
    }
}

// Handle task dragging
function handleTaskDragStart(e) {
    e.target.classList.add('dragging');
    e.dataTransfer.setData('text/plain', JSON.stringify({
        title: e.target.dataset.taskTitle,
        priority: e.target.dataset.priority,
        fromAI: true,
        taskIndex: e.target.dataset.taskIndex
    }));
    e.dataTransfer.effectAllowed = 'copy';
}

function handleTaskDragEnd(e) {
    e.target.classList.remove('dragging');
    // Check if task was successfully dropped (by checking if it's still visible)
    // The task will be removed from AI panel when addAITaskToBoard is called
}

// Add task from AI panel to board
function addAITaskToBoard(taskTitle, status = 'To Do', taskElement = null) {
    fetch('/add-task', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            title: taskTitle,
            status: status,
            project_id: window.PROJECT_ID
        })
    })
    .then(res => res.json())
    .then(data => {
        if (data.success) {
            loadTasks();
            updateProgressSafe();
            // Remove task from AI panel if element provided
            if (taskElement) {
                taskElement.style.opacity = '0';
                taskElement.style.transform = 'translateX(100px)';
                setTimeout(() => {
                    taskElement.remove();
                    // Hide empty task section
                    const taskList = document.getElementById('aiGeneratedTasks');
                    if (taskList && taskList.children.length === 0) {
                        const taskSection = document.getElementById('aiTasksSection');
                        if (taskSection) {
                            taskSection.style.display = 'none';
                        }
                    }
                }, 300);
            }
        }
    })
    .catch(err => console.error('Error adding AI task:', err));
}

// Handle project info requests
async function handleProjectInfo(message, projectTitle) {
    const response = await fetch('/ai/project-info', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            title: projectTitle,
            message: message
        })
    });

    if (response.ok) {
        const data = await response.json();
        return data.response;
    }

    // Fallback response
    return generateProjectInfoResponse(projectTitle, message);
}

// Generate project info response
function generateProjectInfoResponse(projectTitle, message) {
    const messageLower = message.toLowerCase();

    if (messageLower.includes('problem') || messageLower.includes('issue') || messageLower.includes('challenge')) {
        return `Here are common challenges for "${projectTitle}":\n\n` +
               `• **Scope creep** - Requirements may change during development\n` +
               `• **Resource allocation** - Balancing time and team availability\n` +
               `• **Technical complexity** - Unexpected technical hurdles\n` +
               `• **Communication gaps** - Ensuring team alignment\n\n` +
               `Would you like me to suggest solutions for any of these?`;
    }

    if (messageLower.includes('solution') || messageLower.includes('solve') || messageLower.includes('fix')) {
        return `Here are potential solutions for "${projectTitle}":\n\n` +
               `• **Agile methodology** - Iterate in short sprints\n` +
               `• **Regular standups** - Daily team sync-ups\n` +
               `• **Clear documentation** - Document requirements thoroughly\n` +
               `• **Buffer time** - Add contingency for delays\n\n` +
               `Would you like specific recommendations?`;
    }

    return `Here's what you should know about "${projectTitle}":\n\n` +
           `This is a task management project. Key aspects include:\n` +
           `• Breaking down work into manageable tasks\n` +
           `• Tracking progress across different stages\n` +
           `• Collaborating with team members\n` +
           `• Meeting deadlines effectively\n\n` +
           `How can I help you further with this project?`;
}

// Handle suggestion requests
async function handleSuggestions(message, projectTitle) {
    const response = await fetch('/ai/suggestions', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            title: projectTitle,
            message: message
        })
    });

    if (response.ok) {
        const data = await response.json();
        return data.response;
    }

    return generateSuggestions(projectTitle, message);
}

// Generate suggestions
function generateSuggestions(projectTitle, message) {
    const messageLower = message.toLower();

    if (messageLower.includes('improve') || messageLower.includes('optimize')) {
        return `Here are ways to improve "${projectTitle}":\n\n` +
               `• **Automate repetitive tasks** - Save time on manual work\n` +
               `• **Use templates** - Standardize task creation\n` +
               `• **Set up notifications** - Stay on top of deadlines\n` +
               `• **Review regularly** - Weekly progress check-ins\n` +
               `• **Gather feedback** - Continuous improvement`;
    }

    if (messageLower.includes('best practice')) {
        return `Best practices for "${projectTitle}":\n\n` +
               `• Start with clear, measurable goals\n` +
               `• Break large tasks into smaller subtasks\n` +
               `• Assign clear ownership to each task\n` +
               `• Set realistic deadlines\n` +
               `• Track progress consistently`;
    }

    return `Here are some helpful suggestions for "${projectTitle}":\n\n` +
           `1. Define clear objectives before starting\n` +
           `2. Prioritize tasks by importance and urgency\n` +
           `3. Break complex tasks into smaller steps\n` +
           `4. Set realistic deadlines\n` +
           `5. Review progress regularly\n\n` +
           `Would you like more specific advice?`;
}

// General AI chat using DeepSeek API
async function generalAIChat(message, projectTitle) {
    try {
        const response = await fetch('https://api.deepseek.com/chat/completions', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${API_KEY}`
            },
            body: JSON.stringify({
                model: 'deepseek-chat',
                messages: [
                    {
                        role: 'system',
                        content: `You are TaskFlow AI, a helpful assistant for project management and task organization. 
                        You're friendly, concise, and helpful. Always address the user by name if possible.
                        Context: Working with project "${projectTitle}".`
                    },
                    {
                        role: 'user',
                        content: message
                    }
                ],
                max_tokens: 500,
                temperature: 0.7
            })
        });

        if (response.ok) {
            const data = await response.json();
            return data.choices[0].message.content;
        }
    } catch (error) {
        console.error('DeepSeek API error:', error);
    }

    // Fallback for when API is unavailable
    return generateFallbackResponse(message, projectTitle);
}

// Generate fallback response when API is unavailable
function generateFallbackResponse(message, projectTitle) {
    const messageLower = message.toLowerCase();

    if (messageLower.includes('hello') || messageLower.includes('hi')) {
        return `Hello! I'm TaskFlow AI. I'm here to help you with "${projectTitle}".\n\n` +
               `I can assist you with:\n` +
               `• Creating and managing tasks\n` +
               `• Providing project suggestions\n` +
               `• Answering questions about your project\n\n` +
               `How can I help you today?`;
    }

    if (messageLower.includes('task') || messageLower.includes('todo')) {
        return `I can help you manage tasks for "${projectTitle}".\n\n` +
               `Just ask me to "create tasks" or "add tasks" and I'll generate\n` +
               `a comprehensive task list for your project.\n\n` +
               `Would you like me to create some tasks now?`;
    }

    if (messageLower.includes('help')) {
        return `Here's how I can help you with "${projectTitle}":\n\n` +
               `• **Task Management**: "Create tasks for me"\n` +
               `• **Project Info**: "What is this project about?"\n` +
               `• **Suggestions**: "Give me tips to improve"\n` +
               `• **Problem Solving**: "What are common issues?"\n\n` +
               `What would you like to do?`;
    }

    return `I understand you're asking about "${projectTitle}".\n\n` +
           `As TaskFlow AI, I can help you with:\n` +
           `• Creating and organizing tasks\n` +
           `• Providing project insights\n` +
           `• Suggesting solutions\n` +
           `• Offering best practices\n\n` +
           `Could you be more specific about what you need?`;
}

// Add message to chat
function addMessage(role, content) {
    const container = document.getElementById('aiChatMessages');
    if (!container) return;

    const messageDiv = document.createElement('div');
    messageDiv.className = `chat-message ${role}`;

    const avatar = document.createElement('div');
    avatar.className = 'message-avatar';
    avatar.innerHTML = role === 'user' ? '👤' : '🤖';

    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    contentDiv.innerHTML = formatMessage(content);

    messageDiv.appendChild(avatar);
    messageDiv.appendChild(contentDiv);
    container.appendChild(messageDiv);

    // Scroll to bottom
    container.scrollTop = container.scrollHeight;
}

// Format message (convert markdown-like syntax)
function formatMessage(text) {
    return text
        .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
        .replace(/\n/g, '<br>')
        .replace(/•/g, '&bull;');
}

// Show typing indicator
function showTypingIndicator() {
    const container = document.getElementById('aiChatMessages');
    if (!container) return;

    const indicator = document.createElement('div');
    indicator.id = 'typingIndicator';
    indicator.className = 'chat-message ai';
    indicator.innerHTML = `
        <div class="message-avatar">🤖</div>
        <div class="typing-indicator-wrapper" style="background: #f1f5f9; border: 2px solid #e2e8f0; border-radius: 18px; border-bottom-left-radius: 4px; padding: 14px 18px; display: flex; align-items: center; gap: 10px;">
            <span class="typing-label" style="font-size: 11px; color: #667eea; font-weight: 700; text-transform: uppercase;">TaskFlow AI</span>
            <div class="typing-dots" style="display: flex; gap: 6px;">
                <div class="typing-dot" style="width: 9px; height: 9px; background: #667eea; border-radius: 50%; animation: typingBounce 1.4s infinite ease-in-out;"></div>
                <div class="typing-dot" style="width: 9px; height: 9px; background: #667eea; border-radius: 50%; animation: typingBounce 1.4s infinite ease-in-out; animation-delay: 0.2s;"></div>
                <div class="typing-dot" style="width: 9px; height: 9px; background: #667eea; border-radius: 50%; animation: typingBounce 1.4s infinite ease-in-out; animation-delay: 0.4s;"></div>
            </div>
        </div>
    `;
    container.appendChild(indicator);
    container.scrollTop = container.scrollHeight;
}

// Hide typing indicator
function hideTypingIndicator() {
    const indicator = document.getElementById('typingIndicator');
    if (indicator) {
        indicator.remove();
    }
}

// Clear chat
function clearChat() {
    const container = document.getElementById('aiChatMessages');
    if (container) {
        container.innerHTML = `
            <div class="welcome-message">
                <div class="welcome-icon">🤖</div>
                <h3>Welcome to TaskFlow AI!</h3>
                <p>Ask me anything about your project, or request me to create tasks for you.</p>
                <div class="quick-actions">
                    <button onclick="quickAction('Create tasks for this project')">📋 Create Tasks</button>
                    <button onclick="quickAction('What is this project about?')">❓ Project Info</button>
                    <button onclick="quickAction('Give me suggestions to improve')">💡 Suggestions</button>
                </div>
            </div>
        `;
    }
    chatMessages = [];
}

// Quick action button handler
function quickAction(message) {
    const input = document.getElementById('aiChatInput');
    if (input) {
        input.value = message;
        sendMessage();
    }
}

// Export functions to global scope
window.openAIChat = openAIChat;
window.closeAIChat = closeAIChat;
window.toggleAIChat = toggleAIChat;
window.sendMessage = sendMessage;
window.addAITaskToBoard = addAITaskToBoard;
window.quickAction = quickAction;
window.clearChat = clearChat;
