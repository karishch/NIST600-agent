"""
NIST AI RMF 600 Agent
Interactive AI agent for NIST AI Risk Management Framework compliance
"""

import json
import re
from datetime import datetime
from typing import Dict, List, Any
from dataclasses import dataclass
from enum import Enum

class RiskLevel(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

@dataclass
class AISystemProfile:
    name: str
    description: str
    risk_level: RiskLevel
    deployment_stage: str

@dataclass
class ComplianceAssessment:
    system_name: str
    overall_score: float
    function_scores: Dict[str, float]
    recommendations: List[str]
    critical_issues: List[str]
    timestamp: str

class NIST600Agent:
    """Interactive NIST AI RMF compliance agent"""
    
    def __init__(self):
        self.conversation_history = []
        self.current_assessment = None
        
    def greet(self) -> str:
        """Initial greeting"""
        return """
🤖 NIST AI RMF 600 Agent

I help with NIST AI Risk Management Framework compliance:
• Assess AI system compliance
• Explain GOVERN, MAP, MEASURE, MANAGE functions
• Identify risks and provide recommendations
• Generate compliance reports

Commands:
- "assess my system" - Start compliance assessment
- "explain govern" - Learn about governance
- "high risk apps" - Understand high-risk applications
- "report" - Generate assessment report
        """
    
    def process_message(self, user_input: str) -> str:
        """Process user input"""
        user_input = user_input.lower().strip()
        
        if "assess" in user_input:
            return self._handle_assessment()
        elif "govern" in user_input:
            return self._explain_govern()
        elif "map" in user_input:
            return self._explain_map()
        elif "measure" in user_input:
            return self._explain_measure()
        elif "manage" in user_input:
            return self._explain_manage()
        elif "high risk" in user_input:
            return self._explain_high_risk()
        elif "help" in user_input:
            return self._provide_help()
        else:
            return self._handle_general_query(user_input)
    
    def _handle_assessment(self) -> str:
        """Handle assessment request"""
        return """
📋 AI System Assessment

Please describe your AI system:
1. System name and purpose
2. What data it processes
3. Current deployment stage (dev/test/prod)
4. Who it affects

Example: "CreditScore AI processes financial data to approve loans in production, affecting loan applicants"
        """
    
    def assess_system(self, system_info: str) -> ComplianceAssessment:
        """Assess AI system compliance"""
        profile = self._parse_system_info(system_info)
        
        # Calculate scores
        govern_score = 50.0 if profile.risk_level != RiskLevel.HIGH else 30.0
        map_score = 60.0 if "unknown" not in system_info else 40.0
        measure_score = 40.0 if profile.deployment_stage == "production" else 60.0
        manage_score = 45.0
        
        overall_score = (govern_score + map_score + measure_score + manage_score) / 4
        
        recommendations = self._generate_recommendations(profile)
        critical_issues = self._identify_critical_issues(profile)
        
        assessment = ComplianceAssessment(
            system_name=profile.name,
            overall_score=overall_score,
            function_scores={
                "govern": govern_score,
                "map": map_score,
                "measure": measure_score,
                "manage": manage_score
            },
            recommendations=recommendations,
            critical_issues=critical_issues,
            timestamp=datetime.now().isoformat()
        )
        
        self.current_assessment = assessment
        return assessment
    
    def _parse_system_info(self, info: str) -> AISystemProfile:
        """Parse system information"""
        name = "AI System"
        if any(word in info.lower() for word in ["credit", "loan", "hiring", "medical"]):
            risk_level = RiskLevel.HIGH
        else:
            risk_level = RiskLevel.MEDIUM
            
        deployment = "unknown"
        if "production" in info.lower():
            deployment = "production"
        elif "development" in info.lower():
            deployment = "development"
            
        return AISystemProfile(
            name=name,
            description=info,
            risk_level=risk_level,
            deployment_stage=deployment
        )
    
    def _generate_recommendations(self, profile: AISystemProfile) -> List[str]:
        """Generate recommendations"""
        recommendations = [
            "🏛️ Establish AI governance board",
            "📋 Document system requirements and risks",
            "📊 Implement bias monitoring",
            "🚨 Create incident response plan"
        ]
        
        if profile.risk_level == RiskLevel.HIGH:
            recommendations.append("👥 Add human oversight processes")
            
        return recommendations
    
    def _identify_critical_issues(self, profile: AISystemProfile) -> List[str]:
        """Identify critical issues"""
        issues = []
        
        if profile.risk_level == RiskLevel.HIGH:
            issues.append("🚨 High-risk system needs enhanced controls")
            
        if profile.deployment_stage == "production":
            issues.append("⚠️ Production system lacks monitoring")
            
        return issues
    
    def _explain_govern(self) -> str:
        """Explain GOVERN function"""
        return """
🏛️ GOVERN Function - AI Governance

Establishes oversight and accountability:
• Leadership roles and responsibilities
• Risk management policies
• Stakeholder engagement
• Regular governance reviews

AWS Implementation:
• Organizations for centralized control
• IAM for access management
• CloudTrail for audit logging

Best Practices:
✅ Create AI governance board
✅ Define risk appetite
✅ Document policies
✅ Regular reviews
        """
    
    def _explain_map(self) -> str:
        """Explain MAP function"""
        return """
🗺️ MAP Function - Risk Identification

Identifies and assesses AI risks:
• System context documentation
• Risk identification across dimensions
• Impact analysis on stakeholders
• Dependency mapping

Risk Categories:
⚠️ Bias & Fairness
⚠️ Privacy & Security
⚠️ Safety & Reliability
⚠️ Transparency

AWS Implementation:
• SageMaker Model Registry
• Bedrock for model assessment
• Systems Manager for dependencies
        """
    
    def _explain_measure(self) -> str:
        """Explain MEASURE function"""
        return """
📊 MEASURE Function - Monitoring

Continuous monitoring and measurement:
• Performance metrics tracking
• Bias detection and fairness
• Reliability assessment
• Security monitoring

Key Metrics:
📈 Model accuracy and drift
🎯 Fairness across groups
🔒 Security vulnerabilities
⚡ Operational performance

AWS Implementation:
• CloudWatch monitoring
• SageMaker Model Monitor
• SageMaker Clarify for bias
        """
    
    def _explain_manage(self) -> str:
        """Explain MANAGE function"""
        return """
⚖️ MANAGE Function - Risk Mitigation

Implements controls to manage risks:
• Risk mitigation strategies
• Incident response procedures
• Change management
• Human oversight processes

Mitigation Strategies:
🛡️ Technical controls
👥 Human review processes
🔄 Change management
📚 Training and education

AWS Implementation:
• Amazon A2I for human review
• Lambda for incident response
• SageMaker Pipelines for deployment
        """
    
    def _explain_high_risk(self) -> str:
        """Explain high-risk applications"""
        return """
⚠️ High-Risk AI Applications

Critical categories requiring enhanced controls:
🚨 Life & Safety: Medical, autonomous vehicles
👤 Individual Rights: Hiring, credit, justice
🏛️ Democratic: Elections, content moderation
👶 Vulnerable: Children, elderly applications

Enhanced Requirements:
• Mandatory human oversight
• Regular third-party audits
• Comprehensive bias testing
• Detailed documentation
• Incident response procedures

Regulatory Considerations:
📋 EU AI Act requirements
🇺🇸 US Executive Order compliance
🏥 Healthcare regulations
🏦 Financial regulations
        """
    
    def _provide_help(self) -> str:
        """Provide help information"""
        return """
🎯 NIST AI RMF Help

Available Commands:
• "assess my system" - Start compliance assessment
• "explain govern/map/measure/manage" - Learn functions
• "high risk apps" - Understand requirements
• "report" - Generate assessment report

Implementation Steps:
1️⃣ Assess current AI systems
2️⃣ Prioritize high-risk applications
3️⃣ Build governance structure
4️⃣ Implement technical controls
5️⃣ Monitor and improve

Need specific help? Ask about any NIST AI RMF topic!
        """
    
    def _handle_general_query(self, user_input: str) -> str:
        """Handle general queries"""
        return f"""
I can help with NIST AI RMF topics:

🔍 "assess my system" - Compliance evaluation
🏛️ "explain govern" - AI governance
🗺️ "explain map" - Risk identification
📊 "explain measure" - Monitoring
⚖️ "explain manage" - Risk mitigation
⚠️ "high risk apps" - Critical applications

What would you like to know about NIST AI RMF?
        """
    
    def generate_report(self) -> str:
        """Generate assessment report"""
        if not self.current_assessment:
            return "No assessment available. Please assess a system first."
        
        assessment = self.current_assessment
        
        return f"""
📊 NIST AI RMF Compliance Report
{'='*40}

System: {assessment.system_name}
Date: {assessment.timestamp[:10]}
Overall Score: {assessment.overall_score:.1f}/100

Function Scores:
🏛️ GOVERN: {assessment.function_scores['govern']:.1f}/100
🗺️ MAP: {assessment.function_scores['map']:.1f}/100
📊 MEASURE: {assessment.function_scores['measure']:.1f}/100
⚖️ MANAGE: {assessment.function_scores['manage']:.1f}/100

Critical Issues:
{chr(10).join(f"• {issue}" for issue in assessment.critical_issues)}

Recommendations:
{chr(10).join(f"• {rec}" for rec in assessment.recommendations)}

Compliance Level: {'🔴 Non-Compliant' if assessment.overall_score < 50 else '🟡 Partial' if assessment.overall_score < 80 else '🟢 Compliant'}
        """

def main():
    """Main interactive loop"""
    agent = NIST600Agent()
    print(agent.greet())
    
    while True:
        try:
            user_input = input("\n💬 You: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'bye']:
                print("\n👋 Goodbye!")
                break
            
            if user_input.lower() == 'report':
                print(agent.generate_report())
                continue
            
            # Check for system assessment
            if len(user_input) > 30 and any(word in user_input.lower() for word in ['system', 'model', 'processes']):
                assessment = agent.assess_system(user_input)
                print(f"\n🤖 Assessment completed! Score: {assessment.overall_score:.1f}/100")
                print("Type 'report' for full details.")
            else:
                response = agent.process_message(user_input)
                print(f"\n🤖 {response}")
                
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break

if __name__ == "__main__":
    main()