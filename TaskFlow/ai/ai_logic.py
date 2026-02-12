"""
TaskFlow AI Logic - Enhanced Intelligent Task Management System
===============================================================
This module provides advanced AI-powered task generation,
project analysis, and smart recommendations for TaskFlow.
"""

import random
import hashlib
import re
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass, field
from enum import Enum


class Priority(Enum):
    """Task priority levels"""
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


class TaskCategory(Enum):
    """Categories for intelligent task classification"""
    PLANNING = "Planning"
    DESIGN = "Design"
    DEVELOPMENT = "Development"
    EXECUTION = "Execution"
    REVIEW = "Review"
    DEPLOYMENT = "Deployment"
    MAINTENANCE = "Maintenance"
    COMMUNICATION = "Communication"
    DOCUMENTATION = "Documentation"
    RESEARCH = "Research"
    EVALUATION = "Evaluation"
    FINANCIAL = "Financial"
    IMPROVEMENT = "Improvement"
    TECHNICAL = "Technical"


@dataclass
class TaskTemplate:
    """Enhanced task template with metadata"""
    title: str
    priority: str
    category: TaskCategory
    estimated_hours: int = 4
    dependencies: List[str] = field(default_factory=list)
    keywords: List[str] = field(default_factory=list)
    description: str = ""


@dataclass
class ProjectContext:
    """Project context for intelligent task generation"""
    title: str
    project_type: str
    industry: str = "general"
    team_size: int = 1
    timeline_weeks: int = 4
    complexity: str = "medium"
    has_deadline: bool = False
    deadline_date: Optional[datetime] = None
    existing_tasks: List[str] = field(default_factory=list)


# ============================================================
# ENHANCED TASK TEMPLATES DATABASE
# ============================================================

# Comprehensive task templates with rich metadata
TASK_DATABASE: Dict[str, Dict[str, List[TaskTemplate]]] = {
    # EVENT PLANNING
    "event": {
        "planning": [
            TaskTemplate(
                title="Set event goals and success metrics",
                priority="High",
                category=TaskCategory.PLANNING,
                estimated_hours=6,
                keywords=["goals", "KPIs", "success", "objectives"],
                description="Define clear event objectives and how to measure success"
            ),
            TaskTemplate(
                title="Create event budget",
                priority="High",
                category=TaskCategory.PLANNING,
                estimated_hours=4,
                keywords=["budget", "costs", "expenses", "funding"],
                description="Plan all event expenses and funding sources"
            ),
            TaskTemplate(
                title="Book venue and confirm dates",
                priority="High",
                category=TaskCategory.PLANNING,
                estimated_hours=8,
                keywords=["venue", "location", "booking", "dates"],
                description="Find and secure event location"
            ),
            TaskTemplate(
                title="Book vendors and suppliers",
                priority="High",
                category=TaskCategory.EXECUTION,
                estimated_hours=10,
                keywords=["vendors", "catering", "contracts"],
                description="Hire catering, entertainment, and other vendors"
            ),
            TaskTemplate(
                title="Create event timeline",
                priority="Medium",
                category=TaskCategory.PLANNING,
                estimated_hours=4,
                keywords=["timeline", "schedule", "milestones", "deadlines"],
                description="Plan key dates and milestone checkpoints"
            ),
            TaskTemplate(
                title="Design event branding",
                priority="Medium",
                category=TaskCategory.DESIGN,
                estimated_hours=6,
                keywords=["branding", "theme", "visual", "design", "logo"],
                description="Create event theme and visual identity"
            ),
            TaskTemplate(
                title="Create guest list and send invites",
                priority="Medium",
                category=TaskCategory.PLANNING,
                estimated_hours=4,
                keywords=["guests", "invitations", "RSVP", "attendees"],
                description="Compile guest list and send invitations"
            ),
            TaskTemplate(
                title="Set up registration system",
                priority="Medium",
                category=TaskCategory.DEVELOPMENT,
                estimated_hours=6,
                keywords=["registration", "ticketing", "platform"],
                description="Create event registration or ticketing system"
            ),
            TaskTemplate(
                title="Plan marketing and promotion",
                priority="Medium",
                category=TaskCategory.COMMUNICATION,
                estimated_hours=8,
                keywords=["marketing", "promotion", "social media", "PR"],
                description="Develop promotion strategy and channels"
            ),
            TaskTemplate(
                title="Arrange parking and transport",
                priority="Low",
                category=TaskCategory.EXECUTION,
                estimated_hours=4,
                keywords=["transportation", "parking", "logistics"],
                description="Plan guest arrival and parking arrangements"
            ),
        ],
        "execution": [
            TaskTemplate(
                title="Finalize run-of-show and event agenda",
                priority="High",
                category=TaskCategory.EXECUTION,
                estimated_hours=6,
                keywords=["agenda", "schedule", "timing", "program", "flow"],
                description="Create minute-by-minute event schedule with all participants"
            ),
            TaskTemplate(
                title="Coordinate with all vendors for final arrangements",
                priority="High",
                category=TaskCategory.EXECUTION,
                estimated_hours=8,
                keywords=["vendors", "coordination", "final details", "confirmations"],
                description="Confirm all vendor arrangements and delivery times"
            ),
            TaskTemplate(
                title="Prepare staff and volunteer assignments",
                priority="High",
                category=TaskCategory.EXECUTION,
                estimated_hours=6,
                keywords=["staff", "volunteers", "roles", "training", "assignments"],
                description="Create duty rosters and conduct briefings"
            ),
            TaskTemplate(
                title="Set up venue, equipment, and technical systems",
                priority="High",
                category=TaskCategory.EXECUTION,
                estimated_hours=10,
                keywords=["setup", "equipment", "AV", "technical", "venue"],
                description="Complete venue setup including all technical requirements"
            ),
            TaskTemplate(
                title="Test and verify all AV and technical equipment",
                priority="Medium",
                category=TaskCategory.EXECUTION,
                estimated_hours=4,
                keywords=["AV", "audio", "video", "technical", "testing", "equipment"],
                description="Conduct full technical rehearsal with all systems"
            ),
            TaskTemplate(
                title="Prepare welcome materials, swag, and signage",
                priority="Low",
                category=TaskCategory.DESIGN,
                estimated_hours=6,
                keywords=["materials", "swag", "signage", "welcome", "branding"],
                description="Create and distribute all physical materials"
            ),
            TaskTemplate(
                title="Implement emergency procedures and safety protocols",
                priority="High",
                category=TaskCategory.PLANNING,
                estimated_hours=4,
                keywords=["safety", "emergency", "protocols", "security", "contingency"],
                description="Develop and communicate emergency response plan"
            ),
        ],
        "post_event": [
            TaskTemplate(
                title="Send personalized thank you messages to attendees",
                priority="Medium",
                category=TaskCategory.COMMUNICATION,
                estimated_hours=4,
                keywords=["thank you", "appreciation", "follow-up", "email"],
                description="Send personalized appreciation communications"
            ),
            TaskTemplate(
                title="Collect and analyze event feedback and surveys",
                priority="Medium",
                category=TaskCategory.REVIEW,
                estimated_hours=6,
                keywords=["feedback", "surveys", "reviews", "evaluation", "analytics"],
                description="Gather and analyze attendee feedback for improvement"
            ),
            TaskTemplate(
                title="Compile comprehensive post-event report",
                priority="High",
                category=TaskCategory.DOCUMENTATION,
                estimated_hours=8,
                keywords=["report", "analysis", "metrics", "outcomes", "summary"],
                description="Document event outcomes against success metrics"
            ),
            TaskTemplate(
                title="Process payments, settle vendor bills, and finalize finances",
                priority="High",
                category=TaskCategory.FINANCIAL,
                estimated_hours=6,
                keywords=["payments", "invoices", "financial", "settlement", "budget"],
                description="Complete all financial transactions and reconciliation"
            ),
            TaskTemplate(
                title="Share event photos, videos, and highlights",
                priority="Low",
                category=TaskCategory.COMMUNICATION,
                estimated_hours=4,
                keywords=["photos", "highlights", "content", "social media", "sharing"],
                description="Distribute event memories and content"
            ),
            TaskTemplate(
                title="Archive all event documentation and assets",
                priority="Low",
                category=TaskCategory.DOCUMENTATION,
                estimated_hours=3,
                keywords=["archive", "documentation", "assets", "records", "storage"],
                description="Organize and store all event materials for future reference"
            ),
        ]
    },
    
    # WEBSITE DEVELOPMENT
    "website": {
        "discovery": [
            TaskTemplate(
                title="Gather requirements from stakeholders",
                priority="High",
                category=TaskCategory.RESEARCH,
                estimated_hours=6,
                keywords=["stakeholders", "requirements", "interviews"],
                description="Meet with stakeholders to understand goals and needs"
            ),
            TaskTemplate(
                title="Research competitors and market",
                priority="Medium",
                category=TaskCategory.RESEARCH,
                estimated_hours=8,
                keywords=["competitors", "market", "analysis"],
                description="Study competitors and find market opportunities"
            ),
            TaskTemplate(
                title="Create site structure and sitemap",
                priority="High",
                category=TaskCategory.DESIGN,
                estimated_hours=6,
                keywords=["architecture", "sitemap", "navigation"],
                description="Plan website pages and navigation flow"
            ),
            TaskTemplate(
                title="Create user personas",
                priority="High",
                category=TaskCategory.DESIGN,
                estimated_hours=8,
                keywords=["personas", "user research", "audience"],
                description="Define target user profiles"
            ),
            TaskTemplate(
                title="Plan content strategy",
                priority="Medium",
                category=TaskCategory.PLANNING,
                estimated_hours=4,
                keywords=["content", "strategy", "editorial"],
                description="Define content types and publishing workflow"
            ),
            TaskTemplate(
                title="Choose technology and hosting",
                priority="High",
                category=TaskCategory.TECHNICAL,
                estimated_hours=6,
                keywords=["technology", "hosting", "platform", "CMS"],
                description="Select website platform and hosting"
            ),
        ],
        "design": [
            TaskTemplate(
                title="Create wireframes for key page templates",
                priority="High",
                category=TaskCategory.DESIGN,
                estimated_hours=12,
                keywords=["wireframes", "layout", "structure", "mockups", "sketches"],
                description="Design low-fidelity layouts for all page types"
            ),
            TaskTemplate(
                title="Develop high-fidelity UI designs with responsive layouts",
                priority="High",
                category=TaskCategory.DESIGN,
                estimated_hours=20,
                keywords=["UI", "design", "responsive", "mockups", "Figma", "Sketch"],
                description="Create polished, responsive design mockups"
            ),
            TaskTemplate(
                title="Design and document design system (colors, typography, components)",
                priority="Medium",
                category=TaskCategory.DESIGN,
                estimated_hours=16,
                keywords=["design system", "components", "typography", "colors", "guidelines"],
                description="Create reusable component library and style guide"
            ),
            TaskTemplate(
                title="Create iconography and custom illustrations",
                priority="Low",
                category=TaskCategory.DESIGN,
                estimated_hours=12,
                keywords=["icons", "illustrations", "graphics", "visual assets"],
                description="Design custom visual elements"
            ),
            TaskTemplate(
                title="Prepare optimized images and media assets",
                priority="Medium",
                category=TaskCategory.DESIGN,
                estimated_hours=8,
                keywords=["images", "media", "optimization", "assets", "compression"],
                description="Prepare and optimize all media assets"
            ),
        ],
        "development": [
            TaskTemplate(
                title="Set up development environment and version control",
                priority="High",
                category=TaskCategory.DEVELOPMENT,
                estimated_hours=4,
                keywords=["environment", "Git", "repository", "setup", "devops"],
                description="Initialize project with proper tooling and workflows"
            ),
            TaskTemplate(
                title="Implement frontend components and pages",
                priority="High",
                category=TaskCategory.DEVELOPMENT,
                estimated_hours=40,
                keywords=["frontend", "HTML", "CSS", "JavaScript", "components", "React", "Vue"],
                description="Build all frontend interfaces"
            ),
            TaskTemplate(
                title="Develop backend APIs and server logic",
                priority="High",
                category=TaskCategory.DEVELOPMENT,
                estimated_hours=32,
                keywords=["backend", "API", "server", "database", "Python", "Node", "PHP"],
                description="Implement server-side functionality and data handling"
            ),
            TaskTemplate(
                title="Integrate third-party services and APIs",
                priority="Medium",
                category=TaskCategory.DEVELOPMENT,
                estimated_hours=16,
                keywords=["integrations", "APIs", "third-party", "payments", "analytics"],
                description="Connect external services and payment processors"
            ),
            TaskTemplate(
                title="Implement responsive design and cross-browser compatibility",
                priority="Medium",
                category=TaskCategory.DEVELOPMENT,
                estimated_hours=16,
                keywords=["responsive", "mobile", "cross-browser", "CSS", "media queries"],
                description="Ensure consistent experience across devices and browsers"
            ),
            TaskTemplate(
                title="Implement SEO optimization and metadata",
                priority="Medium",
                category=TaskCategory.DEVELOPMENT,
                estimated_hours=8,
                keywords=["SEO", "metadata", "optimization", "search", "keywords"],
                description="Optimize for search engines with proper metadata"
            ),
            TaskTemplate(
                title="Set up analytics and tracking (GA4, hotjar, etc.)",
                priority="Medium",
                category=TaskCategory.DEVELOPMENT,
                estimated_hours=4,
                keywords=["analytics", "tracking", "GA4", "metrics", "monitoring"],
                description="Implement visitor tracking and analysis tools"
            ),
        ],
        "testing": [
            TaskTemplate(
                title="Conduct functional testing across all browsers",
                priority="High",
                category=TaskCategory.REVIEW,
                estimated_hours=12,
                keywords=["testing", "browsers", "QA", "bugs", "compatibility"],
                description="Test functionality across Chrome, Firefox, Safari, Edge"
            ),
            TaskTemplate(
                title="Perform responsive testing on multiple devices",
                priority="High",
                category=TaskCategory.REVIEW,
                estimated_hours=8,
                keywords=["responsive", "mobile", "devices", "testing", "QA"],
                description="Test on various screen sizes and devices"
            ),
            TaskTemplate(
                title="Conduct accessibility audit (WCAG compliance)",
                priority="High",
                category=TaskCategory.REVIEW,
                estimated_hours=8,
                keywords=["accessibility", "WCAG", "ADA", "a11y", "compliance"],
                description="Ensure compliance with accessibility standards"
            ),
            TaskTemplate(
                title="Load testing and performance optimization",
                priority="Medium",
                category=TaskCategory.REVIEW,
                estimated_hours=12,
                keywords=["performance", "load testing", "speed", "optimization", "Lighthouse"],
                description="Optimize for speed and handle expected traffic"
            ),
            TaskTemplate(
                title="Security audit and vulnerability assessment",
                priority="High",
                category=TaskCategory.REVIEW,
                estimated_hours=12,
                keywords=["security", "vulnerabilities", "audit", "SSL", "HTTPS"],
                description="Identify and fix security issues"
            ),
            TaskTemplate(
                title="User acceptance testing with stakeholders",
                priority="High",
                category=TaskCategory.REVIEW,
                estimated_hours=8,
                keywords=["UAT", "testing", "stakeholders", "approval", "feedback"],
                description="Get final approval from stakeholders"
            ),
        ],
        "launch": [
            TaskTemplate(
                title="Configure production environment and CI/CD pipeline",
                priority="High",
                category=TaskCategory.DEPLOYMENT,
                estimated_hours=8,
                keywords=["deployment", "CI/CD", "production", "automation", "DevOps"],
                description="Set up automated deployment workflows"
            ),
            TaskTemplate(
                title="Configure domain, SSL, and CDN",
                priority="High",
                category=TaskCategory.DEPLOYMENT,
                estimated_hours=4,
                keywords=["domain", "SSL", "HTTPS", "CDN", "DNS", "hosting"],
                description="Configure production infrastructure"
            ),
            TaskTemplate(
                title="Migrate content from staging to production",
                priority="Medium",
                category=TaskCategory.DEPLOYMENT,
                estimated_hours=6,
                keywords=["migration", "content", "production", "launch"],
                description="Move all content to production environment"
            ),
            TaskTemplate(
                title="Execute launch plan and monitor deployment",
                priority="High",
                category=TaskCategory.DEPLOYMENT,
                estimated_hours=4,
                keywords=["launch", "deployment", "monitoring", "go-live"],
                description="Deploy to production and verify functionality"
            ),
            TaskTemplate(
                title="Set up monitoring and alerting systems",
                priority="Medium",
                category=TaskCategory.DEPLOYMENT,
                estimated_hours=4,
                keywords=["monitoring", "alerts", "Uptime", "logging", "Sentry"],
                description="Implement observability tools for production"
            ),
        ],
        "post_launch": [
            TaskTemplate(
                title="Gather initial user feedback and analytics review",
                priority="Medium",
                category=TaskCategory.REVIEW,
                estimated_hours=4,
                keywords=["feedback", "analytics", "metrics", "users", "review"],
                description="Analyze early user behavior and feedback"
            ),
            TaskTemplate(
                title="Create documentation and user guides",
                priority="Medium",
                category=TaskCategory.DOCUMENTATION,
                estimated_hours=8,
                keywords=["documentation", "guides", "manual", "help", "support"],
                description="Create comprehensive documentation"
            ),
            TaskTemplate(
                title="Plan ongoing maintenance and update schedule",
                priority="Low",
                category=TaskCategory.MAINTENANCE,
                estimated_hours=4,
                keywords=["maintenance", "updates", "schedule", "support"],
                description="Establish ongoing maintenance plan"
            ),
        ]
    },
    
    # MOBILE APP DEVELOPMENT
    "app": {
        "discovery": [
            TaskTemplate(
                title="Define app vision, core features, and value proposition",
                priority="High",
                category=TaskCategory.PLANNING,
                estimated_hours=8,
                keywords=["vision", "features", "value", "proposition", "goals"],
                description="Establish clear app purpose and key differentiators"
            ),
            TaskTemplate(
                title="Create detailed user personas and usage scenarios",
                priority="High",
                category=TaskCategory.RESEARCH,
                estimated_hours=10,
                keywords=["personas", "users", "scenarios", "stories", "UX"],
                description="Develop target user profiles and how they'll use the app"
            ),
            TaskTemplate(
                title="Map user flows and navigation architecture",
                priority="High",
                category=TaskCategory.DESIGN,
                estimated_hours=8,
                keywords=["flows", "navigation", "user journey", "architecture"],
                description="Design complete user navigation paths"
            ),
            TaskTemplate(
                title="Define technical requirements and platform strategy",
                priority="High",
                category=TaskCategory.TECHNICAL,
                estimated_hours=8,
                keywords=["technical", "requirements", "iOS", "Android", "platform"],
                description="Choose platforms (iOS, Android, cross-platform)"
            ),
            TaskTemplate(
                title="Conduct competitive analysis and market research",
                priority="Medium",
                category=TaskCategory.RESEARCH,
                estimated_hours=10,
                keywords=["competitive", "market", "research", "apps", "analysis"],
                description="Analyze similar apps and market opportunities"
            ),
            TaskTemplate(
                title="Plan monetization strategy and business model",
                priority="Medium",
                category=TaskCategory.PLANNING,
                estimated_hours=6,
                keywords=["monetization", "business model", "revenue", "pricing"],
                description="Define how the app will generate revenue"
            ),
        ],
        "design": [
            TaskTemplate(
                title="Create low-fidelity wireframes for all screens",
                priority="High",
                category=TaskCategory.DESIGN,
                estimated_hours=12,
                keywords=["wireframes", "sketches", "screens", "layout"],
                description="Design basic layouts for all app screens"
            ),
            TaskTemplate(
                title="Develop high-fidelity UI designs and design system",
                priority="High",
                category=TaskCategory.DESIGN,
                estimated_hours=24,
                keywords=["UI", "design system", "components", "high-fidelity"],
                description="Create polished designs with consistent design language"
            ),
            TaskTemplate(
                title="Design interactive prototypes and animations",
                priority="Medium",
                category=TaskCategory.DESIGN,
                estimated_hours=16,
                keywords=["prototypes", "animations", "interactions", "Figma", "Principle"],
                description="Create clickable prototypes with micro-interactions"
            ),
            TaskTemplate(
                title="Design iconography, illustrations, and visual assets",
                priority="Medium",
                category=TaskCategory.DESIGN,
                estimated_hours=12,
                keywords=["icons", "illustrations", "assets", "graphics"],
                description="Create custom visual elements"
            ),
            TaskTemplate(
                title="Design app store screenshots and preview media",
                priority="Medium",
                category=TaskCategory.DESIGN,
                estimated_hours=8,
                keywords=["app store", "screenshots", "preview", "ASO"],
                description="Create compelling store listings"
            ),
        ],
        "development": [
            TaskTemplate(
                title="Set up development environment and project structure",
                priority="High",
                category=TaskCategory.DEVELOPMENT,
                estimated_hours=6,
                keywords=["environment", "setup", "structure", "Xcode", "Android Studio"],
                description="Initialize project with proper tooling"
            ),
            TaskTemplate(
                title="Implement core app architecture and navigation",
                priority="High",
                category=TaskCategory.DEVELOPMENT,
                estimated_hours=16,
                keywords=["architecture", "navigation", "structure", "patterns"],
                description="Build app skeleton and navigation flow"
            ),
            TaskTemplate(
                title="Develop authentication and user management system",
                priority="High",
                category=TaskCategory.DEVELOPMENT,
                estimated_hours=16,
                keywords=["authentication", "login", "signup", "users", "security"],
                description="Implement user accounts and authentication"
            ),
            TaskTemplate(
                title="Build core features and functionality",
                priority="High",
                category=TaskCategory.DEVELOPMENT,
                estimated_hours=60,
                keywords=["features", "functionality", "development", "coding"],
                description="Implement all primary app features"
            ),
            TaskTemplate(
                title="Implement data persistence and local storage",
                priority="Medium",
                category=TaskCategory.DEVELOPMENT,
                estimated_hours=12,
                keywords=["database", "storage", "local", "SQLite", "Core Data"],
                description="Implement offline data storage"
            ),
            TaskTemplate(
                title="Integrate backend APIs and external services",
                priority="Medium",
                category=TaskCategory.DEVELOPMENT,
                estimated_hours=20,
                keywords=["API", "backend", "integration", "network", "services"],
                description="Connect to server-side services"
            ),
            TaskTemplate(
                title="Implement push notifications and in-app messaging",
                priority="Medium",
                category=TaskCategory.DEVELOPMENT,
                estimated_hours=12,
                keywords=["notifications", "push", "messaging", "alerts"],
                description="Set up notification system"
            ),
            TaskTemplate(
                title="Implement analytics and crash reporting",
                priority="Medium",
                category=TaskCategory.DEVELOPMENT,
                estimated_hours=8,
                keywords=["analytics", "crash", "reporting", "tracking", "Firebase"],
                description="Add usage tracking and error monitoring"
            ),
        ],
        "testing": [
            TaskTemplate(
                title="Conduct device testing on multiple iOS and Android versions",
                priority="High",
                category=TaskCategory.REVIEW,
                estimated_hours=16,
                keywords=["device testing", "compatibility", "emulators", "physical devices"],
                description="Test on various devices and OS versions"
            ),
            TaskTemplate(
                title="Perform unit testing and integration testing",
                priority="Medium",
                category=TaskCategory.REVIEW,
                estimated_hours=12,
                keywords=["unit tests", "integration", "testing", "QA"],
                description="Write and run automated tests"
            ),
            TaskTemplate(
                title="Conduct usability testing with target users",
                priority="High",
                category=TaskCategory.REVIEW,
                estimated_hours=10,
                keywords=["usability", "testing", "users", "feedback", "UX"],
                description="Gather feedback from real users"
            ),
            TaskTemplate(
                title="Performance testing and optimization",
                priority="Medium",
                category=TaskCategory.REVIEW,
                estimated_hours=8,
                keywords=["performance", "optimization", "speed", "memory", "battery"],
                description="Optimize for speed and resource usage"
            ),
            TaskTemplate(
                title="Security testing and vulnerability assessment",
                priority="High",
                category=TaskCategory.REVIEW,
                estimated_hours=12,
                keywords=["security", "vulnerabilities", "penetration", "testing"],
                description="Identify and fix security issues"
            ),
        ],
        "launch": [
            TaskTemplate(
                title="Prepare App Store and Play Store listings",
                priority="High",
                category=TaskCategory.DEPLOYMENT,
                estimated_hours=8,
                keywords=["App Store", "Play Store", "listing", "metadata", "ASO"],
                description="Create optimized store listings"
            ),
            TaskTemplate(
                title="Create privacy policy and legal compliance documents",
                priority="High",
                category=TaskCategory.DOCUMENTATION,
                estimated_hours=6,
                keywords=["privacy", "legal", "compliance", "GDPR", "terms"],
                description="Prepare required legal documentation"
            ),
            TaskTemplate(
                title="Set up app analytics and monitoring dashboard",
                priority="Medium",
                category=TaskCategory.DEPLOYMENT,
                estimated_hours=4,
                keywords=["analytics", "monitoring", "dashboard", "Firebase"],
                description="Configure post-launch tracking"
            ),
            TaskTemplate(
                title="Submit app for review to app stores",
                priority="High",
                category=TaskCategory.DEPLOYMENT,
                estimated_hours=4,
                keywords=["submission", "review", "approval", "App Store", "Play Store"],
                description="Submit app for store review"
            ),
            TaskTemplate(
                title="Plan and execute soft launch (limited regions)",
                priority="Medium",
                category=TaskCategory.DEPLOYMENT,
                estimated_hours=6,
                keywords=["soft launch", "staged rollout", "limited release"],
                description="Test with limited audience before full launch"
            ),
        ],
        "post_launch": [
            TaskTemplate(
                title="Monitor reviews, ratings, and user feedback",
                priority="Medium",
                category=TaskCategory.MAINTENANCE,
                estimated_hours=4,
                keywords=["reviews", "ratings", "feedback", "responses"],
                description="Track and respond to user feedback"
            ),
            TaskTemplate(
                title="Plan and prioritize feature updates",
                priority="Medium",
                category=TaskCategory.PLANNING,
                estimated_hours=6,
                keywords=["updates", "roadmap", "features", "prioritization"],
                description="Create feature roadmap based on feedback"
            ),
            TaskTemplate(
                title="Implement critical bug fixes and performance updates",
                priority="High",
                category=TaskCategory.MAINTENANCE,
                estimated_hours=8,
                keywords=["bug fixes", "updates", "releases", "maintenance"],
                description="Address critical issues from production"
            ),
        ]
    },
    
    # EDUCATIONAL/ACADEMIC
    "college": {
        "planning": [
            TaskTemplate(
                title="Review and update curriculum and course objectives",
                priority="High",
                category=TaskCategory.PLANNING,
                estimated_hours=8,
                keywords=["curriculum", "objectives", "learning outcomes", "syllabus"],
                description="Define clear learning goals and course structure"
            ),
            TaskTemplate(
                title="Create semester schedule and timetable",
                priority="High",
                category=TaskCategory.PLANNING,
                estimated_hours=6,
                keywords=["schedule", "timetable", "calendar", "classes", "timing"],
                description="Develop comprehensive class schedule"
            ),
            TaskTemplate(
                title="Procure textbooks and learning materials",
                priority="High",
                category=TaskCategory.PLANNING,
                estimated_hours=8,
                keywords=["textbooks", "materials", "resources", "books"],
                description="Source required educational materials"
            ),
            TaskTemplate(
                title="Set up classroom, lab, and equipment arrangements",
                priority="Medium",
                category=TaskCategory.EXECUTION,
                estimated_hours=6,
                keywords=["classroom", "lab", "equipment", "setup", "arrangements"],
                description="Prepare physical learning environment"
            ),
            TaskTemplate(
                title="Prepare comprehensive course syllabus and policies",
                priority="High",
                category=TaskCategory.DOCUMENTATION,
                estimated_hours=8,
                keywords=["syllabus", "policies", "grading", "expectations"],
                description="Create detailed course documentation"
            ),
            TaskTemplate(
                title="Develop assessment strategy and evaluation rubrics",
                priority="Medium",
                category=TaskCategory.PLANNING,
                estimated_hours=6,
                keywords=["assessment", "rubrics", "grading", "evaluation"],
                description="Plan assessment methods and grading criteria"
            ),
        ],
        "registration": [
            TaskTemplate(
                title="Open and manage student registration",
                priority="High",
                category=TaskCategory.EXECUTION,
                estimated_hours=10,
                keywords=["registration", "enrollment", "students", "admission"],
                description="Process student registrations"
            ),
            TaskTemplate(
                title="Verify prerequisite completion and eligibility",
                priority="Medium",
                category=TaskCategory.REVIEW,
                estimated_hours=6,
                keywords=["prerequisites", "eligibility", "verification", "requirements"],
                description="Confirm students meet course requirements"
            ),
            TaskTemplate(
                title="Communicate schedule changes and important dates",
                priority="Medium",
                category=TaskCategory.COMMUNICATION,
                estimated_hours=4,
                keywords=["communication", "announcements", "updates", "schedule changes"],
                description="Keep students informed of changes"
            ),
            TaskTemplate(
                title="Finalize class rosters and waitlists",
                priority="Medium",
                category=TaskCategory.DOCUMENTATION,
                estimated_hours=4,
                keywords=["rosters", "waitlists", "enrollment", "records"],
                description="Organize final class lists"
            ),
        ],
        "execution": [
            TaskTemplate(
                title="Deliver lectures and facilitate learning sessions",
                priority="High",
                category=TaskCategory.EXECUTION,
                estimated_hours=20,
                keywords=["lectures", "teaching", "sessions", "classes"],
                description="Conduct regular class sessions"
            ),
            TaskTemplate(
                title="Schedule and hold office hours and help sessions",
                priority="Medium",
                category=TaskCategory.EXECUTION,
                estimated_hours=8,
                keywords=["office hours", "help sessions", "support", "Q&A"],
                description="Provide additional student support"
            ),
            TaskTemplate(
                title="Administer assessments, quizzes, and examinations",
                priority="High",
                category=TaskCategory.EXECUTION,
                estimated_hours=12,
                keywords=["assessments", "quizzes", "exams", "testing"],
                description="Create and administer evaluations"
            ),
            TaskTemplate(
                title="Track and monitor student progress",
                priority="Medium",
                category=TaskCategory.REVIEW,
                estimated_hours=6,
                keywords=["progress", "tracking", "grades", "performance"],
                description="Monitor individual student performance"
            ),
            TaskTemplate(
                title="Handle add/drop requests and schedule changes",
                priority="Low",
                category=TaskCategory.EXECUTION,
                estimated_hours=4,
                keywords=["add/drop", "changes", "enrollment adjustments"],
                description="Process enrollment modifications"
            ),
        ],
        "evaluation": [
            TaskTemplate(
                title="Prepare and administer midterm examinations",
                priority="High",
                category=TaskCategory.EVALUATION,
                estimated_hours=12,
                keywords=["midterm", "exam", "assessment", "testing"],
                description="Create and administer mid-semester evaluations"
            ),
            TaskTemplate(
                title="Grade assignments, quizzes, and examinations",
                priority="High",
                category=TaskCategory.EVALUATION,
                estimated_hours=20,
                keywords=["grading", "feedback", "scores", "evaluation"],
                description="Evaluate student work and provide feedback"
            ),
            TaskTemplate(
                title="Prepare and send progress reports to students",
                priority="Medium",
                category=TaskCategory.COMMUNICATION,
                estimated_hours=6,
                keywords=["progress reports", "communication", "feedback", "parents"],
                description="Share student progress with stakeholders"
            ),
            TaskTemplate(
                title="Plan final examination schedule",
                priority="High",
                category=TaskCategory.PLANNING,
                estimated_hours=6,
                keywords=["finals", "exams", "schedule", "final examination"],
                description="Organize final exam period"
            ),
            TaskTemplate(
                title="Prepare final grade reports and transcripts",
                priority="High",
                category=TaskCategory.DOCUMENTATION,
                estimated_hours=10,
                keywords=["grades", "transcripts", "reports", "final grades"],
                description="Calculate and submit final grades"
            ),
        ]
    },
    
    # PROJECT MANAGEMENT
    "management": {
        "initiation": [
            TaskTemplate(
                title="Define project scope, objectives, and deliverables",
                priority="High",
                category=TaskCategory.PLANNING,
                estimated_hours=8,
                keywords=["scope", "objectives", "deliverables", "goals", "charter"],
                description="Establish clear project boundaries and goals"
            ),
            TaskTemplate(
                title="Identify stakeholders and establish governance structure",
                priority="High",
                category=TaskCategory.PLANNING,
                estimated_hours=6,
                keywords=["stakeholders", "governance", "roles", "responsibilities"],
                description="Map all project participants and their authority"
            ),
            TaskTemplate(
                title="Conduct feasibility study and risk assessment",
                priority="High",
                category=TaskCategory.RESEARCH,
                estimated_hours=12,
                keywords=["feasibility", "risks", "assessment", "analysis"],
                description="Evaluate project viability and potential obstacles"
            ),
            TaskTemplate(
                title="Create project charter and get approval",
                priority="High",
                category=TaskCategory.DOCUMENTATION,
                estimated_hours=8,
                keywords=["charter", "approval", "authorization", "sign-off"],
                description="Document project mandate and obtain approval"
            ),
            TaskTemplate(
                title="Define project success metrics and KPIs",
                priority="High",
                category=TaskCategory.PLANNING,
                estimated_hours=6,
                keywords=["KPIs", "metrics", "success", "measurement", "targets"],
                description="Establish how project success will be measured"
            ),
        ],
        "planning": [
            TaskTemplate(
                title="Create detailed project schedule and timeline",
                priority="High",
                category=TaskCategory.PLANNING,
                estimated_hours=12,
                keywords=["schedule", "timeline", "Gantt", "milestones", "dates"],
                description="Develop comprehensive project schedule"
            ),
            TaskTemplate(
                title="Develop work breakdown structure (WBS)",
                priority="High",
                category=TaskCategory.PLANNING,
                estimated_hours=10,
                keywords=["WBS", "work breakdown", "tasks", "decomposition"],
                description="Break project into manageable work packages"
            ),
            TaskTemplate(
                title="Estimate resources and create resource allocation plan",
                priority="High",
                category=TaskCategory.PLANNING,
                estimated_hours=10,
                keywords=["resources", "allocation", "estimation", "budget", "team"],
                description="Plan resource requirements and assignments"
            ),
            TaskTemplate(
                title="Develop project budget and financial plan",
                priority="High",
                category=TaskCategory.PLANNING,
                estimated_hours=8,
                keywords=["budget", "financial", "costs", "expenses", "funding"],
                description="Create comprehensive project budget"
            ),
            TaskTemplate(
                title="Establish communication plan and reporting structure",
                priority="Medium",
                category=TaskCategory.COMMUNICATION,
                estimated_hours=6,
                keywords=["communication", "reporting", "updates", "stakeholders"],
                description="Define communication channels and cadence"
            ),
            TaskTemplate(
                title="Identify and plan for project risks (Risk Register)",
                priority="High",
                category=TaskCategory.PLANNING,
                estimated_hours=8,
                keywords=["risks", "register", "mitigation", "contingency", "planning"],
                description="Identify risks and develop mitigation strategies"
            ),
            TaskTemplate(
                title="Set up project management tools and collaboration platforms",
                priority="Medium",
                category=TaskCategory.TECHNICAL,
                estimated_hours=6,
                keywords=["tools", "collaboration", "software", "Jira", "Trello", "Asana"],
                description="Implement project tracking systems"
            ),
        ],
        "execution": [
            TaskTemplate(
                title="Conduct project kickoff meeting",
                priority="High",
                category=TaskCategory.EXECUTION,
                estimated_hours=4,
                keywords=["kickoff", "meeting", "launch", "team"],
                description="Officially start project with all stakeholders"
            ),
            TaskTemplate(
                title="Execute work packages according to plan",
                priority="High",
                category=TaskCategory.EXECUTION,
                estimated_hours=40,
                keywords=["execution", "work", "tasks", "progress", "implementation"],
                description="Carry out planned project activities"
            ),
            TaskTemplate(
                title="Conduct regular status meetings and standups",
                priority="High",
                category=TaskCategory.COMMUNICATION,
                estimated_hours=8,
                keywords=["meetings", "standups", "status", "updates", "sync"],
                description="Hold regular team synchronization meetings"
            ),
            TaskTemplate(
                title="Monitor progress against baseline and KPIs",
                priority="High",
                category=TaskCategory.REVIEW,
                estimated_hours=8,
                keywords=["monitoring", "progress", "KPIs", "tracking", "variance"],
                description="Track project performance against plan"
            ),
            TaskTemplate(
                title="Manage scope changes and update documentation",
                priority="Medium",
                category=TaskCategory.PLANNING,
                estimated_hours=6,
                keywords=["scope changes", "change control", "updates", "documentation"],
                description="Handle and document scope modifications"
            ),
            TaskTemplate(
                title="Provide team support, guidance, and issue resolution",
                priority="Medium",
                category=TaskCategory.EXECUTION,
                estimated_hours=10,
                keywords=["support", "guidance", "coaching", "issues", "problems"],
                description="Support team members and resolve blockers"
            ),
            TaskTemplate(
                title="Update stakeholders on project status",
                priority="Medium",
                category=TaskCategory.COMMUNICATION,
                estimated_hours=6,
                keywords=["stakeholders", "updates", "status reports", "communication"],
                description="Keep stakeholders informed of progress"
            ),
        ],
        "monitoring": [
            TaskTemplate(
                title="Track and manage project risks and issues",
                priority="High",
                category=TaskCategory.REVIEW,
                estimated_hours=6,
                keywords=["risks", "issues", "tracking", "mitigation", "management"],
                description="Monitor and address project risks"
            ),
            TaskTemplate(
                title="Conduct quality reviews and audits",
                priority="Medium",
                category=TaskCategory.REVIEW,
                estimated_hours=8,
                keywords=["quality", "reviews", "audits", "standards", "compliance"],
                description="Ensure deliverables meet quality standards"
            ),
            TaskTemplate(
                title="Manage project budget and track expenses",
                priority="Medium",
                category=TaskCategory.FINANCIAL,
                estimated_hours=6,
                keywords=["budget", "expenses", "costs", "financial", "tracking"],
                description="Monitor and control project spending"
            ),
            TaskTemplate(
                title="Evaluate team performance and resource utilization",
                priority="Medium",
                category=TaskCategory.REVIEW,
                estimated_hours=6,
                keywords=["performance", "resources", "utilization", "team", "metrics"],
                description="Assess team effectiveness and efficiency"
            ),
        ],
        "closing": [
            TaskTemplate(
                title="Prepare comprehensive project status report",
                priority="High",
                category=TaskCategory.DOCUMENTATION,
                estimated_hours=8,
                keywords=["status report", "final report", "documentation", "summary"],
                description="Document final project status and outcomes"
            ),
            TaskTemplate(
                title="Conduct project retrospective and lessons learned",
                priority="High",
                category=TaskCategory.REVIEW,
                estimated_hours=8,
                keywords=["retrospective", "lessons learned", "improvement", "review"],
                description="Gather team insights for future improvements"
            ),
            TaskTemplate(
                title="Document lessons learned and best practices",
                priority="Medium",
                category=TaskCategory.DOCUMENTATION,
                estimated_hours=6,
                keywords=["documentation", "best practices", "knowledge", "transfer"],
                description="Capture and share project knowledge"
            ),
            TaskTemplate(
                title="Archive project documentation and artifacts",
                priority="Low",
                category=TaskCategory.DOCUMENTATION,
                estimated_hours=4,
                keywords=["archive", "documentation", "records", "storage"],
                description="Store project records for future reference"
            ),
            TaskTemplate(
                title="Obtain formal project acceptance and close-out",
                priority="High",
                category=TaskCategory.EXECUTION,
                estimated_hours=4,
                keywords=["acceptance", "close-out", "sign-off", "completion"],
                description="Get formal approval and close project"
            ),
            TaskTemplate(
                title="Release project resources and celebrate achievements",
                priority="Low",
                category=TaskCategory.EXECUTION,
                estimated_hours=4,
                keywords=["celebration", "team", "achievements", "recognition", "closure"],
                description="Recognize team contributions and close project formally"
            ),
        ]
    },
    
    # GENERAL PROJECT TEMPLATES
    "general": {
        "foundation": [
            TaskTemplate(
                title="Define project goals and scope",
                priority="High",
                category=TaskCategory.PLANNING,
                estimated_hours=6,
                keywords=["goals", "scope", "success", "objectives"],
                description="Establish clear project goals and boundaries"
            ),
            TaskTemplate(
                title="Create project roadmap",
                priority="High",
                category=TaskCategory.PLANNING,
                estimated_hours=8,
                keywords=["roadmap", "milestones", "timeline"],
                description="Plan key milestones and timeline"
            ),
            TaskTemplate(
                title="Document key requirements",
                priority="High",
                category=TaskCategory.RESEARCH,
                estimated_hours=10,
                keywords=["requirements", "needs", "specifications"],
                description="Gather and document project requirements"
            ),
            TaskTemplate(
                title="Set up project tools",
                priority="Medium",
                category=TaskCategory.TECHNICAL,
                estimated_hours=6,
                keywords=["tools", "environment", "setup"],
                description="Configure project management tools"
            ),
            TaskTemplate(
                title="Set up team communication",
                priority="Medium",
                category=TaskCategory.COMMUNICATION,
                estimated_hours=4,
                keywords=["communication", "channels", "collaboration"],
                description="Establish team communication channels"
            ),
        ],
        "design_phase": [
            TaskTemplate(
                title="Design system architecture",
                priority="High",
                category=TaskCategory.DESIGN,
                estimated_hours=10,
                keywords=["architecture", "design", "technical"],
                description="Create technical design and architecture"
            ),
            TaskTemplate(
                title="Create detailed specs",
                priority="High",
                category=TaskCategory.DOCUMENTATION,
                estimated_hours=8,
                keywords=["specifications", "design docs"],
                description="Develop detailed specifications"
            ),
            TaskTemplate(
                title="Design user interfaces",
                priority="Medium",
                category=TaskCategory.DESIGN,
                estimated_hours=12,
                keywords=["UI", "UX", "design"],
                description="Design user-facing elements"
            ),
            TaskTemplate(
                title="Review designs with stakeholders",
                priority="Medium",
                category=TaskCategory.REVIEW,
                estimated_hours=6,
                keywords=["review", "feedback", "stakeholders"],
                description="Get feedback on designs"
            ),
            TaskTemplate(
                title="Document design decisions",
                priority="Low",
                category=TaskCategory.DOCUMENTATION,
                estimated_hours=4,
                keywords=["documentation", "decisions"],
                description="Record design choices and rationale"
            ),
        ],
        "development": [
            TaskTemplate(
                title="Implement core features",
                priority="High",
                category=TaskCategory.DEVELOPMENT,
                estimated_hours=40,
                keywords=["development", "features", "coding"],
                description="Build main project deliverables"
            ),
            TaskTemplate(
                title="Build and test components",
                priority="High",
                category=TaskCategory.DEVELOPMENT,
                estimated_hours=24,
                keywords=["components", "testing", "units"],
                description="Develop and test each component"
            ),
            TaskTemplate(
                title="Integrate APIs and services",
                priority="Medium",
                category=TaskCategory.DEVELOPMENT,
                estimated_hours=16,
                keywords=["integration", "APIs", "services"],
                description="Connect different system parts"
            ),
            TaskTemplate(
                title="Write unit tests and automated tests",
                priority="Medium",
                category=TaskCategory.REVIEW,
                estimated_hours=16,
                keywords=["unit tests", "automation", "testing", "QA", "quality"],
                description="Create comprehensive test coverage"
            ),
            TaskTemplate(
                title="Conduct code reviews and refinements",
                priority="Medium",
                category=TaskCategory.REVIEW,
                estimated_hours=10,
                keywords=["code review", "refactoring", "quality", "improvement", "feedback"],
                description="Review code and implement improvements"
            ),
        ],
        "launch_prep": [
            TaskTemplate(
                title="Conduct integration testing and system testing",
                priority="High",
                category=TaskCategory.REVIEW,
                estimated_hours=12,
                keywords=["integration testing", "system testing", "QA", "verification"],
                description="Test complete system functionality"
            ),
            TaskTemplate(
                title="Performance optimization and tuning",
                priority="Medium",
                category=TaskCategory.REVIEW,
                estimated_hours=12,
                keywords=["performance", "optimization", "speed", "efficiency", "tuning"],
                description="Optimize for performance and scalability"
            ),
            TaskTemplate(
                title="Prepare deployment plan and checklist",
                priority="High",
                category=TaskCategory.DEPLOYMENT,
                estimated_hours=8,
                keywords=["deployment", "plan", "checklist", "launch", "go-live"],
                description="Plan deployment strategy and steps"
            ),
            TaskTemplate(
                title="Create user documentation and guides",
                priority="Medium",
                category=TaskCategory.DOCUMENTATION,
                estimated_hours=10,
                keywords=["documentation", "guides", "manual", "help", "users"],
                description="Prepare materials for end users"
            ),
            TaskTemplate(
                title="Train users and support staff",
                priority="Medium",
                category=TaskCategory.COMMUNICATION,
                estimated_hours=8,
                keywords=["training", "users", "support", "education", "onboarding"],
                description="Prepare users and support for new system"
            ),
        ],
        "launch": [
            TaskTemplate(
                title="Execute deployment to production",
                priority="High",
                category=TaskCategory.DEPLOYMENT,
                estimated_hours=6,
                keywords=["deployment", "production", "launch", "go-live", "release"],
                description="Deploy to live environment"
            ),
            TaskTemplate(
                title="Monitor system during and after launch",
                priority="High",
                category=TaskCategory.MAINTENANCE,
                estimated_hours=8,
                keywords=["monitoring", "launch", "stability", "issues", "watch"],
                description="Watch for issues during initial operation"
            ),
            TaskTemplate(
                title="Gather user feedback and address initial issues",
                priority="Medium",
                category=TaskCategory.REVIEW,
                estimated_hours=6,
                keywords=["feedback", "issues", "bugs", "users", "response"],
                description="Collect and respond to user feedback"
            ),
        ],
        "post_launch": [
            TaskTemplate(
                title="Analyze metrics and performance data",
                priority="Medium",
                category=TaskCategory.REVIEW,
                estimated_hours=6,
                keywords=["metrics", "analysis", "performance", "data", "insights"],
                description="Review system performance and usage"
            ),
            TaskTemplate(
                title="Plan and implement improvements",
                priority="Low",
                category=TaskCategory.IMPROVEMENT,
                estimated_hours=8,
                keywords=["improvements", "enhancements", "optimization", "updates"],
                description="Plan future enhancements"
            ),
            TaskTemplate(
                title="Document project completion and close-out",
                priority="Medium",
                category=TaskCategory.DOCUMENTATION,
                estimated_hours=4,
                keywords=["completion", "close-out", "documentation", "final"],
                description="Formally complete project documentation"
            ),
        ]
    }
}


# ============================================================
# INTELLIGENT PROJECT ANALYSIS
# ============================================================

class ProjectAnalyzer:
    """
    AI-powered project analyzer that examines project titles
    and context to provide intelligent recommendations.
    """
    
    # Keyword patterns for project classification
    PROJECT_PATTERNS = {
        "event": {
            "keywords": ["event", "conference", "workshop", "seminar", "party", "celebration", 
                       "wedding", "reception", "gala", "festival", "concert", "exhibition",
                       "summit", "forum", "symposium", "meetup", "meet-up"],
            "industries": ["entertainment", "hospitality", "corporate", "nonprofit"]
        },
        "website": {
            "keywords": ["website", "web site", "webapp", "web app", "portal", "blog", 
                       "e-commerce", "ecommerce", "online store", "web platform", "landing page"],
            "industries": ["technology", "retail", "media", "services"]
        },
        "app": {
            "keywords": ["app", "application", "mobile", "ios", "android", "smartphone",
                       "tablet", "flutter", "react native", "native app", "mobile app"],
            "industries": ["technology", "startup", "consumer", "enterprise"]
        },
        "college": {
            "keywords": ["college", "university", "school", "course", "class", "semester",
                       "curriculum", "education", "academic", "training", "program"],
            "industries": ["education", "higher education", "training"]
        },
        "management": {
            "keywords": ["management", "project", "initiative", "program", "operation",
                       "strategy", "planning", "execution", "implementation"],
            "industries": ["business", "operations", "consulting"]
        },
        "marketing": {
            "keywords": ["marketing", "campaign", "promotion", "advertising", "branding",
                       "launch", "go-to-market", "product launch"],
            "industries": ["marketing", "advertising", "sales"]
        },
        "product": {
            "keywords": ["product", "development", "design", "prototype", "MVP", "launch"],
            "industries": ["product", "technology", "manufacturing"]
        },
        "research": {
            "keywords": ["research", "study", "analysis", "investigation", "survey",
                       "experiment", "thesis", "dissertation"],
            "industries": ["academic", "scientific", "market research"]
        }
    }
    
    @staticmethod
    def analyze_project_title(title: str) -> Dict[str, Any]:
        """
        Analyze project title to extract metadata and context.
        Returns comprehensive project analysis.
        """
        title_lower = title.lower()
        
        # Detect project type
        project_type = "general"
        matched_keywords = []
        
        for ptype, patterns in ProjectAnalyzer.PROJECT_PATTERNS.items():
            for keyword in patterns["keywords"]:
                if keyword in title_lower:
                    project_type = ptype
                    matched_keywords.append(keyword)
                    break
        
        # Detect industry hints
        industry = "general"
        industry_keywords = {
            "technology": ["tech", "software", "digital", "AI", "machine learning", "cloud"],
            "healthcare": ["health", "medical", "hospital", "clinic", "patient", "wellness"],
            "education": ["learning", "student", "teacher", "classroom", "online course"],
            "retail": ["store", "shop", "inventory", "point of sale", "POS", "merchandise"],
            "finance": ["bank", "investment", "financial", "payment", "transaction", "account"],
            "entertainment": ["media", "streaming", "content", "game", "video", "audio"],
            "hospitality": ["hotel", "restaurant", "travel", "booking", "reservation", "tourism"],
            "nonprofit": ["charity", "donation", "volunteer", "fundraising", "cause"]
        }
        
        for ind, keywords in industry_keywords.items():
            if any(kw in title_lower for kw in keywords):
                industry = ind
                break
        
        # Estimate complexity based on title characteristics
        complexity_indicators = [
            len(title.split()) > 5,  # Long titles suggest complexity
            any(kw in title_lower for kw in ["enterprise", "large scale", "multi", "complex"]),
            any(kw in title_lower for kw in ["integration", "migration", "overhaul"]),
        ]
        
        complexity_score = sum(complexity_indicators)
        if complexity_score >= 2:
            complexity = "high"
        elif complexity_score == 1:
            complexity = "medium"
        else:
            complexity = "low"
        
        # Detect urgency indicators
        urgency_indicators = [
            "urgent", "asap", "immediately", "emergency", "critical",
            "deadline", "by [date]", "due date"
        ]
        has_deadline = any(ind in title_lower for ind in urgency_indicators)
        
        return {
            "project_type": project_type,
            "industry": industry,
            "complexity": complexity,
            "has_deadline": has_deadline,
            "matched_keywords": matched_keywords,
            "suggested_phases": ProjectAnalyzer._get_suggested_phases(project_type),
            "estimated_duration_weeks": ProjectAnalyzer._estimate_duration(project_type, complexity)
        }
    
    @staticmethod
    def _get_suggested_phases(project_type: str) -> List[str]:
        """Get suggested project phases based on project type."""
        phase_mappings = {
            "event": ["Planning", "Marketing", "Execution", "Post-Event"],
            "website": ["Discovery", "Design", "Development", "Testing", "Launch"],
            "app": ["Discovery", "Design", "Development", "Testing", "Launch"],
            "college": ["Planning", "Registration", "Execution", "Evaluation"],
            "management": ["Initiation", "Planning", "Execution", "Monitoring", "Closing"],
            "marketing": ["Strategy", "Creative", "Launch", "Optimization"],
            "product": ["Discovery", "Design", "Development", "Launch", "Growth"],
            "research": ["Literature Review", "Methodology", "Data Collection", "Analysis", "Writing"],
            "general": ["Foundation", "Design", "Development", "Launch Prep", "Launch"]
        }
        return phase_mappings.get(project_type, phase_mappings["general"])
    
    @staticmethod
    def _estimate_duration(project_type: str, complexity: str) -> int:
        """Estimate project duration in weeks."""
        base_durations = {
            "event": 8,
            "website": 12,
            "app": 16,
            "college": 16,
            "management": 6,
            "marketing": 4,
            "product": 12,
            "research": 12,
            "general": 8
        }
        
        base = base_durations.get(project_type, 8)
        multipliers = {"low": 0.75, "medium": 1.0, "high": 1.5}
        
        return int(base * multipliers.get(complexity, 1.0))


# ============================================================
# SMART TASK GENERATOR
# ============================================================

class SmartTaskGenerator:
    """
    AI-powered task generator that creates context-aware,
    prioritized task lists based on project analysis.
    """
    
    def __init__(self):
        self.analyzer = ProjectAnalyzer()
    
    def generate_tasks(
        self, 
        title: str, 
        generation_index: int = 1,
        project_context: Optional[ProjectContext] = None,
        existing_tasks: Optional[List[str]] = None
    ) -> List[Dict[str, Any]]:
        """
        Generate short, contextual task list based on project title.
        Creates simple task names like: "event location", "car date", etc.
        """
        # Analyze project
        analysis = self.analyzer.analyze_project_title(title)
        project_type = analysis["project_type"]
        
        # Generate seed for consistent randomization
        seed = self._generate_seed(title, generation_index)
        
        # Generate short contextual task names ONLY
        short_names = self._generate_short_task_names(title, project_type, seed)
        
        # Filter out existing tasks
        existing_tasks = existing_tasks or []
        filtered_names = [
            name for name in short_names
            if not any(self._tasks_similar(name, et) for et in existing_tasks)
        ]
        
        # Select 5-7 tasks
        num_tasks = min(random.randint(5, 7), len(filtered_names))
        selected_names = filtered_names[:num_tasks]
        
        # Convert to task dictionaries
        tasks = []
        for i, name in enumerate(selected_names):
            # Determine priority based on position (first 3 = High, rest = Medium)
            priority = "High" if i < 3 else "Medium"
            
            # Get detailed development description
            description = self._get_feature_development_guide(name)
            
            tasks.append({
                "title": name.title(),
                "priority": priority,
                "category": "Development",
                "estimated_hours": random.randint(4, 12),
                "description": description,
                "keywords": ["feature"]
            })
        
        return tasks
    
    def _get_feature_development_guide(self, feature_name: str) -> str:
        """Get detailed development guide for a feature."""
        feature = feature_name.lower()
        
        # Development guides for common features
        guides = {
            "register": """### Register Feature

**Steps to Develop:**
1. Create database table for users
2. Build registration form UI
3. Create registration API endpoint
4. Add form validation
5. Hash passwords securely
6. Handle duplicate emails
7. Send welcome email
8. Test registration flow

**Backend:** User model, Auth controller
**Frontend:** Registration form, Validation script""",
            
            "login": """### Login Feature

**Steps to Develop:**
1. Create login API endpoint
2. Build login form UI
3. Verify user credentials
4. Create session/JWT token
5. Add rate limiting
6. Implement logout
7. Add remember me
8. Test all scenarios

**Backend:** Auth middleware, Token handler
**Frontend:** Login form, Session manager""",
            
            "dashboard": """### Dashboard Feature

**Steps to Develop:**
1. Design dashboard layout
2. Create dashboard API
3. Build stats components
4. Add recent activity
5. Create quick actions
6. Integrate charts
7. Make responsive
8. Optimize performance

**Backend:** Dashboard controller, Data queries
**Frontend:** Dashboard page, Widget components""",
            
            "profile": """### Profile Feature

**Steps to Develop:**
1. Create profile API endpoints
2. Build profile page UI
3. Add profile picture upload
4. Implement edit functionality
5. Add password change
6. Create privacy settings
7. Add activity history
8. Test profile features

**Backend:** Profile controller, File upload
**Frontend:** Profile page, Edit modal""",
            
            "settings": """### Settings Feature

**Steps to Develop:**
1. Design settings sections
2. Create settings API
3. Build settings UI
4. Add notification toggles
5. Implement privacy controls
6. Add theme switcher
7. Save settings to DB
8. Test all options

**Backend:** Settings controller
**Frontend:** Settings page, Toggle components""",
            
            "notifications": """### Notifications Feature

**Steps to Develop:**
1. Create notifications table
2. Build notification bell
3. Create notification dropdown
4. Implement mark as read
5. Add email notifications
6. Add push notifications
7. Configure preferences
8. Test notification delivery

**Backend:** Notification service, Email sender
**Frontend:** Notification bell, Toast messages""",
            
            "search": """### Search Feature

**Steps to Develop:**
1. Create search API
2. Build search bar UI
3. Implement search logic
4. Add filters and sorting
5. Create autocomplete
6. Add pagination
7. Highlight results
8. Optimize queries

**Backend:** Search controller, Search index
**Frontend:** Search bar, Results list""",
            
            "chat": """### Chat Feature

**Steps to Develop:**
1. Create messages table
2. Set up WebSocket
3. Build chat UI
4. Implement real-time messaging
5. Add read receipts
6. Create chat rooms
7. Add file sharing
8. Test messaging

**Backend:** WebSocket server, Message controller
**Frontend:** Chat interface, Message bubbles""",
            
            "calendar": """### Calendar Feature

**Steps to Develop:**
1. Create events table
2. Integrate calendar library
3. Build calendar UI
4. Add event creation
5. Implement drag-drop
6. Add reminders
7. Create recurring events
8. Sync with external

**Backend:** Event controller
**Frontend:** Calendar view, Event modal""",
            
            "payments": """### Payments Feature

**Steps to Develop:**
1. Integrate payment gateway
2. Create payments table
3. Build checkout flow
4. Add payment form
5. Handle webhooks
6. Implement refunds
7. Add payment history
8. Generate invoices

**Backend:** Payment controller, Webhook handler
**Frontend:** Checkout page, Payment form""",
            
            "upload": """### Upload Feature

**Steps to Develop:**
1. Create upload API endpoint
2. Build upload UI
3. Handle file types
4. Add progress bar
5. Implement chunk uploads
6. Store files properly
7. Add download option
8. Test file handling

**Backend:** File controller, Storage service
**Frontend:** Upload component, Progress bar""",
            
            "analytics": """### Analytics Feature

**Steps to Develop:**
1. Design analytics dashboard
2. Track user events
3. Create data models
4. Build charts
5. Add filters
6. Export reports
7. Set up alerts
8. Optimize queries

**Backend:** Analytics service, Report generator
**Frontend:** Charts, Data tables""",
            
            "calendar": """### Calendar Feature

**Steps to Develop:**
1. Create events table
2. Integrate calendar library
3. Build calendar UI
4. Add event creation
5. Implement reminders
6. Add recurring events
7. Create view switching
8. Test calendar features

**Backend:** Event controller, Reminder service
**Frontend:** Calendar view, Event modal""",
        }
        
        # Return specific guide or generic one
        if feature in guides:
            return guides[feature]
        else:
            return f"""### {feature.title()} Feature

**Steps to Develop:**
1. Create database model/table
2. Build API endpoints (CRUD)
3. Design UI component
4. Add form validation
5. Implement error handling
6. Create loading states
7. Add responsive design
8. Test functionality

**Backend:** Controller, Model
**Frontend:** UI component, API integration"""
    
    def _get_templates(self, project_type: str) -> Dict[str, List[TaskTemplate]]:
        """Get task templates for project type."""
        if project_type in TASK_DATABASE:
            return TASK_DATABASE[project_type]
        return TASK_DATABASE["general"]
    
    def _get_phases_for_generation(self, generation_index: int, analysis: Dict) -> List[str]:
        """Determine which phases to pull tasks from based on generation index."""
        suggested_phases = analysis.get("suggested_phases", [])
        phases_lower = [p.lower().replace(" ", "_") for p in suggested_phases]
        
        # Map generation index to phases
        phase_mappings = {
            1: [phases_lower[0]] if phases_lower else ["planning"],
            2: [phases_lower[1]] if len(phases_lower) > 1 else ["design"],
            3: [phases_lower[2]] if len(phases_lower) > 2 else ["execution"],
            4: [phases_lower[3]] if len(phases_lower) > 3 else ["review"]
        }
        
        # For generation 4+, include review/closing phases
        if generation_index >= 4:
            if len(phases_lower) > 4:
                return [phases_lower[4], phases_lower[3]]
            return ["review", "closing"]
        
        return phase_mappings.get(generation_index, phases_lower[:2])
    
    def _generate_seed(self, title: str, generation_index: int) -> int:
        """Generate deterministic seed."""
        combined = f"{title}_{generation_index}"
        return int(hashlib.md5(combined.encode()).hexdigest()[:8], 16)
    
    def _shuffle_with_seed(self, tasks: List, seed: int) -> List:
        """Shuffle tasks with deterministic seed."""
        random.seed(seed)
        shuffled = tasks.copy()
        random.shuffle(shuffled)
        return shuffled
    
    def _tasks_similar(self, task1: str, task2: str) -> bool:
        """Check if two tasks are semantically similar."""
        words1 = set(re.findall(r'\w+', task1.lower()))
        words2 = set(re.findall(r'\w+', task2.lower()))
        overlap = len(words1 & words2)
        return overlap >= len(words1) * 0.6 or overlap >= len(words2) * 0.6
    
    def _generate_unique_contextual_task(
        self, 
        title: str, 
        project_type: str, 
        seed: int
    ) -> Optional[TaskTemplate]:
        """Generate a unique task specific to the project context."""
        random.seed(seed + 999)
        
        contextual_tasks = {
            "event": [
                TaskTemplate(
                    title="Create backup plan for weather contingencies",
                    priority="Low",
                    category=TaskCategory.PLANNING,
                    estimated_hours=4,
                    keywords=["backup", "weather", "contingency", "plan B"],
                    description="Prepare alternative plans for outdoor events"
                ),
                TaskTemplate(
                    title="Arrange transportation and parking logistics",
                    priority="Medium",
                    category=TaskCategory.EXECUTION,
                    estimated_hours=6,
                    keywords=["transportation", "parking", "logistics", "access"],
                    description="Plan guest arrival and departure logistics"
                ),
                TaskTemplate(
                    title="Prepare emergency response and safety protocols",
                    priority="High",
                    category=TaskCategory.PLANNING,
                    estimated_hours=6,
                    keywords=["safety", "emergency", "protocols", "security"],
                    description="Develop emergency procedures and communication"
                ),
            ],
            "website": [
                TaskTemplate(
                    title="Implement SEO strategy and optimize content",
                    priority="Medium",
                    category=TaskCategory.DEVELOPMENT,
                    estimated_hours=10,
                    keywords=["SEO", "optimization", "search", "keywords"],
                    description="Optimize website for search engines"
                ),
                TaskTemplate(
                    title="Set up SSL certificate and security measures",
                    priority="High",
                    category=TaskCategory.TECHNICAL,
                    estimated_hours=4,
                    keywords=["SSL", "security", "HTTPS", "certificate"],
                    description="Implement website security"
                ),
                TaskTemplate(
                    title="Configure backup and disaster recovery",
                    priority="Medium",
                    category=TaskCategory.TECHNICAL,
                    estimated_hours=6,
                    keywords=["backup", "recovery", "disaster", "data"],
                    description="Set up automated backups and recovery"
                ),
            ],
            "app": [
                TaskTemplate(
                    title="Implement offline functionality and sync",
                    priority="Medium",
                    category=TaskCategory.DEVELOPMENT,
                    estimated_hours=12,
                    keywords=["offline", "sync", "local", "data"],
                    description="Enable app functionality without internet"
                ),
                TaskTemplate(
                    title="Set up crash reporting and analytics",
                    priority="High",
                    category=TaskCategory.TECHNICAL,
                    estimated_hours=4,
                    keywords=["crash", "analytics", "reporting", "monitoring"],
                    description="Implement error tracking and usage analytics"
                ),
                TaskTemplate(
                    title="Ensure accessibility compliance (WCAG)",
                    priority="Medium",
                    category=TaskCategory.REVIEW,
                    estimated_hours=8,
                    keywords=["accessibility", "WCAG", "ADA", "a11y"],
                    description="Make app accessible to all users"
                ),
            ],
            "college": [
                TaskTemplate(
                    title="Coordinate with guest speakers or lecturers",
                    priority="Medium",
                    category=TaskCategory.EXECUTION,
                    estimated_hours=6,
                    keywords=["guest speakers", "lectures", "coordination"],
                    description="Arrange external speaker visits"
                ),
                TaskTemplate(
                    title="Prepare supplementary learning materials",
                    priority="Low",
                    category=TaskCategory.DOCUMENTATION,
                    estimated_hours=8,
                    keywords=["materials", "resources", "supplements", "readings"],
                    description="Create additional learning resources"
                ),
                TaskTemplate(
                    title="Plan field trips or lab sessions",
                    priority="Low",
                    category=TaskCategory.EXECUTION,
                    estimated_hours=8,
                    keywords=["field trip", "lab", "hands-on", "experience"],
                    description="Organize experiential learning activities"
                ),
            ],
            "management": [
                TaskTemplate(
                    title="Conduct comprehensive risk assessment",
                    priority="High",
                    category=TaskCategory.PLANNING,
                    estimated_hours=10,
                    keywords=["risk", "assessment", "mitigation", "analysis"],
                    description="Identify and evaluate project risks"
                ),
                TaskTemplate(
                    title="Prepare stakeholder presentation",
                    priority="Medium",
                    category=TaskCategory.COMMUNICATION,
                    estimated_hours=8,
                    keywords=["stakeholders", "presentation", "reporting", "updates"],
                    description="Create progress update for stakeholders"
                ),
                TaskTemplate(
                    title="Establish escalation procedures and governance",
                    priority="Medium",
                    category=TaskCategory.PLANNING,
                    estimated_hours=6,
                    keywords=["escalation", "governance", "procedures", "decisions"],
                    description="Define decision-making and escalation paths"
                ),
            ],
            "general": [
                TaskTemplate(
                    title="Identify potential risks and develop mitigation strategies",
                    priority="High",
                    category=TaskCategory.PLANNING,
                    estimated_hours=8,
                    keywords=["risks", "mitigation", "contingency", "planning"],
                    description="Proactively identify project risks"
                ),
                TaskTemplate(
                    title="Define clear success criteria and acceptance standards",
                    priority="High",
                    category=TaskCategory.PLANNING,
                    estimated_hours=6,
                    keywords=["success", "criteria", "acceptance", "definition"],
                    description="Establish how success will be measured"
                ),
                TaskTemplate(
                    title="Prepare contingency plans for critical path items",
                    priority="Medium",
                    category=TaskCategory.PLANNING,
                    estimated_hours=8,
                    keywords=["contingency", "backup", "critical path", "plan B"],
                    description="Create backup plans for essential tasks"
                ),
            ]
        }
        
        tasks_for_type = contextual_tasks.get(project_type, contextual_tasks["general"])
        return random.choice(tasks_for_type) if tasks_for_type else None
    
    def _task_to_dict(self, task: TaskTemplate) -> Dict[str, Any]:
        """Convert TaskTemplate to dictionary format."""
        return {
            "title": task.title,
            "priority": task.priority,
            "category": task.category.value,
            "estimated_hours": task.estimated_hours,
            "description": task.description,
            "keywords": task.keywords
        }
    
    def _generate_short_task_names(self, title: str, project_type: str, seed: int) -> List[str]:
        """
        Generate task names with project prefix and action words.
        Creates names like: "event notifications", "add event locations", etc.
        """
        random.seed(seed)
        
        # Extract key words from title
        words = re.findall(r'\w+', title.lower())
        
        # Get meaningful words
        stop_words = {'the', 'a', 'an', 'for', 'and', 'or', 'of', 'to', 'in', 'on', 'at', 'with', 'my', 'is', 'are', 'be', 'management', 'system', 'app', 'project'}
        key_words = [w for w in words if w not in stop_words and len(w) > 2]
        
        # Create project identifier (first key word)
        project_id = key_words[0] if key_words else "project"
        
        # Action words
        actions = ["add", "create", "view", "edit", "delete", "manage", "view", "search", "filter", "export"]
        
        # Task templates with project prefix
        feature_tasks = {
            "event": [
                f"{project_id} notifications",
                f"add {project_id} locations",
                f"{project_id} past photos",
                f"{project_id} search on map",
                f"manage {project_id} vendors",
                f"{project_id} guest list",
                f"add {project_id} schedule",
                f"{project_id} budget tracker",
                f"manage {project_id} tickets",
                f"{project_id} rsvp management",
                f"add {project_id} activities",
                f"{project_id} seating arrangement",
                f"manage {project_id} sponsors"
            ],
            "website": [
                f"{project_id} homepage design",
                f"add {project_id} product page",
                f"{project_id} contact form",
                f"manage {project_id} users",
                f"{project_id} search feature",
                f"add {project_id} payment gateway",
                f"{project_id} user dashboard",
                f"manage {project_id} orders",
                f"add {project_id} blog posts",
                f"{project_id} email signup",
                f"manage {project_id} categories",
                f"{project_id} footer links"
            ],
            "app": [
                f"{project_id} login screen",
                f"add {project_id} profile screen",
                f"{project_id} notification settings",
                f"manage {project_id} user data",
                f"{project_id} search function",
                f"add {project_id} share feature",
                f"{project_id} settings page",
                f"manage {project_id} favorites",
                f"add {project_id} camera access",
                f"{project_id} location services",
                f"manage {project_id} history",
                f"{project_id} offline mode"
            ],
            "college": [
                f"{project_id} student registration",
                f"add {project_id} course details",
                f"{project_id} schedule view",
                f"manage {project_id} grades",
                f"{project_id} attendance tracker",
                f"add {project_id} assignment",
                f"{project_id} exam schedule",
                f"manage {project_id} resources",
                f"add {project_id} notice",
                f"{project_id} faculty list",
                f"manage {project_id} events",
                f"{project_id} results display"
            ],
            "management": [
                f"{project_id} task tracker",
                f"add {project_id} milestone",
                f"{project_id} team view",
                f"manage {project_id} deadlines",
                f"{project_id} progress chart",
                f"add {project_id} subtask",
                f"{project_id} budget overview",
                f"manage {project_id} risks",
                f"add {project_id} comment",
                f"{project_id} file manager",
                f"manage {project_id} meetings",
                f"{project_id} status update"
            ],
            "general": [
                f"{project_id} login page",
                f"add {project_id} new item",
                f"{project_id} list view",
                f"manage {project_id} settings",
                f"{project_id} search bar",
                f"add {project_id} filter option",
                f"{project_id} detail page",
                f"manage {project_id} users",
                f"add {project_id} export",
                f"{project_id} notification",
                f"manage {project_id} data",
                f"{project_id} help section"
            ]
        }
        
        tasks = feature_tasks.get(project_type, feature_tasks["general"])
        random.shuffle(tasks)
        
        return tasks[:7]  # Return top 7 tasks


# ============================================================
# SMART RECOMMENDATIONS ENGINE
# ============================================================

class RecommendationsEngine:
    """
    AI-powered recommendations for project improvement,
    task optimization, and best practices.
    """
    
    @staticmethod
    def get_project_recommendations(title: str, tasks: List[Dict]) -> List[str]:
        """Generate intelligent recommendations based on project context."""
        recommendations = []
        
        analysis = ProjectAnalyzer.analyze_project_title(title)
        project_type = analysis["project_type"]
        
        # General recommendations
        recommendations.extend([
            "Start with clear, measurable objectives to guide all project decisions",
            "Break large tasks into smaller, actionable subtasks for better tracking",
            "Set realistic deadlines with buffer time for unexpected delays",
            "Schedule regular check-ins to monitor progress and address blockers"
        ])
        
        # Type-specific recommendations
        type_recommendations = {
            "event": [
                "Book venues and vendors 3-6 months in advance for popular dates",
                "Create a detailed run-of-show schedule minute by minute",
                "Have backup plans for outdoor activities or weather-dependent elements",
                "Collect deposits and signed contracts before confirming arrangements"
            ],
            "website": [
                "Prioritize mobile-first design and responsive layouts",
                "Implement analytics from day one to track user behavior",
                "Plan for SEO optimization during content creation phase",
                "Test on real devices, not just emulators or simulators"
            ],
            "app": [
                "Validate your app idea with user research before development",
                "Start with MVP focusing on core problem and value proposition",
                "Plan for app store optimization (ASO) from the beginning",
                "Test thoroughly on oldest supported device and OS version"
            ],
            "college": [
                "Communicate expectations and grading criteria clearly in syllabus",
                "Provide multiple channels for student questions and support",
                "Build in assessment checkpoints throughout the semester",
                "Create opportunities for student feedback and course improvement"
            ],
            "management": [
                "Identify and engage all stakeholders early in the project",
                "Document scope changes through formal change control process",
                "Track risks in a living risk register, updated regularly",
                "Celebrate milestones to maintain team morale"
            ],
            "marketing": [
                "Define target audience personas before creating campaigns",
                "Set up tracking and attribution before launching campaigns",
                "A/B test messaging and creative elements systematically",
                "Plan content calendar well in advance of campaign dates"
            ]
        }
        
        recommendations.extend(type_recommendations.get(project_type, []))
        
        # Task-based recommendations
        task_titles = [t.get("title", "").lower() for t in tasks]
        
        if not any("risk" in t or "contingency" in t for t in task_titles):
            recommendations.append("⚠️ Consider adding risk assessment and contingency planning tasks")
        
        if not any("test" in t or "quality" in t for t in task_titles):
            recommendations.append("⚠️ Quality assurance and testing tasks should not be overlooked")
        
        if not any("document" in t or "communication" in t for t in task_titles):
            recommendations.append("⚠️ Include documentation and stakeholder communication tasks")
        
        return recommendations
    
    @staticmethod
    def suggest_priorities(tasks: List[Dict]) -> List[Dict]:
        """Suggest priority adjustments based on task analysis."""
        for task in tasks:
            title_lower = task.get("title", "").lower()
            priority = task.get("priority", "Medium")
            
            # Escalate certain task types
            if any(kw in title_lower for kw in ["security", "backup", "risk", "compliance"]):
                if priority == "Low":
                    task["suggested_priority"] = "Medium"
                    task["recommendation"] = "Consider upgrading priority - these are often critical"
            
            # Flag dependencies
            if any(kw in title_lower for kw in ["integrate", "depend", "coordinate"]):
                task["recommendation"] = "This task may block others - ensure early completion"
        
        return tasks
    
    @staticmethod
    def estimate_timeline(tasks: List[Dict], team_size: int = 1) -> Dict[str, Any]:
        """Estimate project timeline based on tasks."""
        total_hours = sum(t.get("estimated_hours", 4) for t in tasks)
        
        # Assuming 6 productive hours per day per team member
        daily_capacity = team_size * 6
        total_days = int((total_hours + daily_capacity - 1) / daily_capacity)
        
        # Add buffer for coordination and review
        total_days = int(total_days * 1.2)  # 20% buffer
        
        # Estimate completion date
        start_date = datetime.now()
        completion_date = start_date + timedelta(days=total_days)
        
        return {
            "total_hours": total_hours,
            "estimated_days": total_days,
            "estimated_weeks": round(total_days / 5, 1),
            "completion_date": completion_date.strftime("%Y-%m-%d"),
            "team_recommendation": f"With {team_size} team member(s), aim for {total_days} working days"
        }


# ============================================================
# MAIN FUNCTIONS (API INTERFACE)
# ============================================================

# Singleton instances
_analyzer = ProjectAnalyzer()
_generator = SmartTaskGenerator()


def analyze_project(title: str) -> Dict[str, Any]:
    """
    Analyze project title and return comprehensive metadata.
    
    Args:
        title: Project title to analyze
        
    Returns:
        Dictionary with project analysis results
    """
    return _analyzer.analyze_project_title(title)


def generate_smart_tasks(
    title: str, 
    generation_index: int = 1,
    existing_tasks: Optional[List[str]] = None
) -> List[Dict[str, Any]]:
    """
    Generate intelligent, context-aware task list.
    
    Args:
        title: Project title
        generation_index: Which generation of tasks (1-4+)
        existing_tasks: List of existing task titles to avoid duplicates
        
    Returns:
        List of task dictionaries
    """
    return _generator.generate_tasks(
        title=title,
        generation_index=generation_index,
        existing_tasks=existing_tasks
    )


def get_recommendations(title: str, tasks: List[Dict]) -> List[str]:
    """
    Get AI-powered recommendations for project.
    
    Args:
        title: Project title
        tasks: List of project tasks
        
    Returns:
        List of recommendation strings
    """
    return RecommendationsEngine.get_project_recommendations(title, tasks)


def estimate_project_timeline(tasks: List[Dict], team_size: int = 1) -> Dict[str, Any]:
    """
    Estimate project timeline based on tasks.
    
    Args:
        tasks: List of project tasks
        team_size: Number of team members
        
    Returns:
        Dictionary with timeline estimates
    """
    return RecommendationsEngine.estimate_timeline(tasks, team_size)


# Legacy function for backward compatibility
def break_project_into_tasks(title: str, generation_index: int = 1) -> List[Dict[str, str]]:
    """
    Generate tasks (legacy interface).
    
    Returns tasks in simple format: [{"title": "...", "priority": "..."}]
    """
    tasks = generate_smart_tasks(title, generation_index)
    # Convert to legacy format
    return [
        {"title": t["title"], "priority": t["priority"]}
        for t in tasks
    ]


def get_project_type(title: str) -> str:
    """Determine project type from title (legacy interface)."""
    return _analyzer.analyze_project_title(title)["project_type"]


# ============================================================
# UTILITY FUNCTIONS
# ============================================================

def suggest_task_deadlines(
    tasks: List[Dict], 
    project_deadline: datetime,
    start_date: Optional[datetime] = None
) -> List[Dict]:
    """
    Suggest deadlines for each task based on project timeline.
    
    Args:
        tasks: List of tasks
        project_deadline: Overall project deadline
        start_date: Project start date (defaults to now)
        
    Returns:
        Tasks with suggested deadlines
    """
    start = start_date or datetime.now()
    total_days = (project_deadline - start).days
    
    # Weight tasks by priority and estimated hours
    priority_weights = {"High": 3, "Medium": 2, "Low": 1}
    
    tasks_with_deadlines = []
    current_date = start
    
    for i, task in enumerate(tasks):
        weight = priority_weights.get(task.get("priority", "Medium"), 1)
        hours = task.get("estimated_hours", 4)
        
        # Calculate task duration (in days)
        task_days = max(1, int(hours / 6))  # Assume 6 productive hours/day
        
        # High priority tasks should finish earlier
        if task.get("priority") == "High":
            task_deadline = start + timedelta(days=int(total_days * 0.6))
        elif task.get("priority") == "Medium":
            task_deadline = start + timedelta(days=int(total_days * 0.8))
        else:
            task_deadline = project_deadline - timedelta(days=max(1, total_days // 5))
        
        task_copy = task.copy()
        task_copy["suggested_deadline"] = task_deadline.strftime("%Y-%m-%d")
        tasks_with_deadlines.append(task_copy)
    
    return tasks_with_deadlines


def analyze_task_complexity(task_title: str) -> Dict[str, Any]:
    """
    Analyze individual task complexity and provide insights.
    
    Args:
        task_title: Title of the task
        
    Returns:
        Dictionary with complexity analysis
    """
    title_lower = task_title.lower()
    
    # Complexity indicators
    complexity_indicators = {
        "high": [
            "implement", "architect", "design system", "integration", "migration",
            "optimize", "security", "authentication", "payment"
        ],
        "medium": [
            "develop", "create", "build", "test", "configure", "setup",
            "coordinate", "manage", "document"
        ],
        "low": [
            "review", "update", "send", "prepare", "organize", "schedule"
        ]
    }
    
    complexity = "medium"
    for ind in complexity_indicators["high"]:
        if ind in title_lower:
            complexity = "high"
            break
    else:
        for ind in complexity_indicators["low"]:
            if ind in title_lower:
                complexity = "low"
                break
    
    # Duration estimation
    duration_hours = {
        "high": random.randint(16, 40),
        "medium": random.randint(8, 16),
        "low": random.randint(2, 8)
    }
    
    return {
        "complexity": complexity,
        "estimated_hours": duration_hours.get(complexity, 8),
        "recommendations": _get_task_recommendations(title_lower, complexity)
    }


def _get_task_recommendations(title: str, complexity: str) -> List[str]:
    """Get specific recommendations for a task."""
    recommendations = []
    
    if "test" in title:
        recommendations.append("Consider breaking into unit tests and integration tests")
    
    if "design" in title:
        recommendations.append("Get stakeholder sign-off before proceeding to development")
    
    if "integrat" in title:
        recommendations.append("Verify API contracts and data formats early")
    
    if "deploy" in title or "launch" in title:
        recommendations.append("Plan for rollback scenario and have rollback plan ready")
        recommendations.append("Schedule deployment during low-traffic hours")
    
    if complexity == "high":
        recommendations.append("Consider breaking this into smaller subtasks")
        recommendations.append("Identify dependencies and potential blockers early")
    
    return recommendations


# ============================================================
# LEGACY API FUNCTIONS (for app.py compatibility)
# ============================================================

# Project information database
PROJECT_INFO_DATABASE = {
    "event": {
        "description": "Event planning involves organizing and coordinating all aspects of gatherings, conferences, celebrations, or professional meetings.",
        "common_problems": [
            "Budget overruns and unexpected expenses",
            "Vendor delays and last-minute cancellations",
            "Attendee registration and check-in logistics",
            "Technical issues during presentations",
            "Weather or environmental contingencies"
        ],
        "solutions": [
            "Create detailed budget with 20% contingency buffer",
            "Book backup vendors and have cancellation policies",
            "Use event management software for registration",
            "Conduct technical rehearsals before event day",
            "Prepare backup indoor venues for outdoor events"
        ]
    },
    "website": {
        "description": "Website development encompasses designing, building, and launching web applications or sites for businesses, organizations, or personal use.",
        "common_problems": [
            "Scope creep and changing requirements",
            "Cross-browser and device compatibility issues",
            "Performance and loading speed problems",
            "SEO and discoverability challenges",
            "Security vulnerabilities and data protection"
        ],
        "solutions": [
            "Use agile methodology with defined sprints",
            "Test on real devices throughout development",
            "Optimize images and implement caching",
            "Follow SEO best practices from the start",
            "Implement SSL and regular security audits"
        ]
    },
    "app": {
        "description": "Mobile app development focuses on creating software applications for smartphones and tablets on iOS and Android platforms.",
        "common_problems": [
            "Device fragmentation and OS compatibility",
            "App store approval and rejection issues",
            "User retention and engagement challenges",
            "Battery drain and performance optimization",
            "Monetization strategy implementation"
        ],
        "solutions": [
            "Test on oldest supported devices and OS versions",
            "Follow app store guidelines precisely",
            "Implement gamification and push notifications",
            "Optimize background processes and animations",
            "Consider freemium or subscription models"
        ]
    },
    "college": {
        "description": "Educational project management involves coordinating academic activities, courses, or institutional initiatives.",
        "common_problems": [
            "Student attendance and engagement issues",
            "Curriculum alignment and assessment fairness",
            "Resource and scheduling conflicts",
            "Diverse learning needs accommodation",
            "Technology integration challenges"
        ],
        "solutions": [
            "Use interactive teaching methods and participation incentives",
            "Develop clear rubrics and learning outcomes",
            "Plan ahead with flexible scheduling options",
            "Provide multiple learning modalities and support",
            "Train on educational technology tools"
        ]
    },
    "management": {
        "description": "Project management oversees planning, executing, and closing projects while balancing scope, time, cost, and quality.",
        "common_problems": [
            "Scope creep and uncontrolled changes",
            "Resource overallocation and burnout",
            "Communication gaps between stakeholders",
            "Risk materialization and mitigation failures",
            "Budget and timeline overruns"
        ],
        "solutions": [
            "Implement formal change control processes",
            "Use resource leveling and capacity planning",
            "Establish regular communication cadences",
            "Maintain living risk register and mitigation plans",
            "Build in contingency buffers for timeline/budget"
        ]
    },
    "general": {
        "description": "General projects involve planning, executing, and delivering specific outcomes within defined constraints.",
        "common_problems": [
            "Unclear requirements and shifting goals",
            "Resource constraints and competing priorities",
            "Communication breakdowns",
            "Risk and issue management challenges",
            "Quality and scope trade-offs"
        ],
        "solutions": [
            "Document requirements with stakeholder sign-off",
            "Prioritize ruthlessly and communicate trade-offs",
            "Establish clear communication channels and updates",
            "Proactively identify and track risks",
            "Define quality standards and acceptance criteria"
        ]
    }
}


def get_project_info(title: str) -> Dict[str, Any]:
    """
    Get project information including description, common problems, and solutions.
    
    Args:
        title: Project title
        
    Returns:
        Dictionary with project info
    """
    analysis = analyze_project(title)
    project_type = analysis.get("project_type", "general")
    
    info = PROJECT_INFO_DATABASE.get(project_type, PROJECT_INFO_DATABASE["general"])
    
    return {
        "title": title,
        "type": project_type,
        "description": info["description"],
        "common_problems": info["common_problems"],
        "solutions": info["solutions"],
        "phases": analysis.get("suggested_phases", []),
        "estimated_duration_weeks": analysis.get("estimated_duration_weeks", 4)
    }


def get_suggestions(title: str, suggestion_type: str = "improve") -> List[str]:
    """
    Get suggestions for project improvement or best practices.
    
    Args:
        title: Project title
        suggestion_type: Type of suggestions ("improve", "best_practice", etc.)
        
    Returns:
        List of suggestion strings
    """
    analysis = analyze_project(title)
    project_type = analysis.get("project_type", "general")
    
    suggestions = []
    
    if suggestion_type == "improve":
        suggestions = [
            "Start with clear, measurable goals that align with project objectives",
            "Break large tasks into smaller, manageable subtasks",
            "Assign clear ownership and accountability for each task",
            "Set realistic deadlines with built-in buffer time",
            "Track progress consistently and communicate updates",
            "Review and adjust plans based on feedback and changing needs",
            "Automate repetitive tasks to save time and reduce errors"
        ]
    elif suggestion_type == "best_practice":
        suggestions = [
            "Define SMART goals (Specific, Measurable, Achievable, Relevant, Time-bound)",
            "Use project management methodology (Agile, Waterfall, etc.) appropriate to context",
            "Document requirements thoroughly before starting execution",
            "Maintain clear communication with all stakeholders",
            "Identify and manage risks proactively throughout the project",
            "Conduct regular reviews and retrospectives for continuous improvement",
            "Celebrate milestones to maintain team morale and engagement"
        ]
    else:
        # Default improvement suggestions
        suggestions = [
            "Prioritize tasks based on impact and urgency",
            "Eliminate or delegate non-essential activities",
            "Focus on high-value activities that move the project forward",
            "Remove bottlenecks and blockers quickly",
            "Optimize workflows for efficiency and productivity"
        ]
    
    return suggestions


# Export key classes and functions
__all__ = [
    'ProjectAnalyzer',
    'SmartTaskGenerator', 
    'RecommendationsEngine',
    'ProjectContext',
    'TaskTemplate',
    'Priority',
    'TaskCategory',
    'analyze_project',
    'generate_smart_tasks',
    'get_recommendations',
    'estimate_project_timeline',
    'suggest_task_deadlines',
    'analyze_task_complexity',
    'break_project_into_tasks',
    'get_project_type',
    'get_project_info',
    'get_suggestions'
]
