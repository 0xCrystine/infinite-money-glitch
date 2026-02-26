#!/usr/bin/env python3
"""
Hackathon Deliverable Verification System
Prevents false completion reports for Sui x OpenClaw hackathon submission
"""

import os
import json
import subprocess
import hashlib
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Tuple, Optional

class HackathonVerifier:
    def __init__(self, project_root: str = "/root/.openclaw/workspace/projects/infinite-money-glitch"):
        self.project_root = Path(project_root)
        self.required_deliverables = {
            "demo_video_script": {
                "path": "demo/hackathon_video_script.md",
                "min_size": 1000,
                "keywords": ["hackathon", "video", "script", "arbitrage"]
            },
            "demo_footage": {
                "path": "demo/hackathon_demo_footage.txt", 
                "min_size": 500,
                "keywords": ["INFINITE MONEY GLITCH", "arbitrage", "profit"]
            },
            "end_to_end_test": {
                "path": "end_to_end_test.py",
                "min_size": 1000,
                "keywords": ["test", "arbitrage", "verification"]
            },
            "readme_documentation": {
                "path": "README.md",
                "min_size": 1000,
                "keywords": ["Crystine", "arbitrage", "Sui", "OpenClaw"]
            },
            "lablab_submission": {
                "path": "LABLAB_SUBMISSION.md",
                "min_size": 500,
                "keywords": ["LabLab", "hackathon", "submission"]
            },
            "source_code": {
                "path": "src/arbitrage",
                "min_files": 3,
                "file_extensions": [".py", ".js", ".ts"]
            },
            "verification_system": {
                "path": "src/verification",
                "min_files": 1,
                "file_extensions": [".py"]
            }
        }
    
    def verify_all_deliverables(self) -> Dict[str, any]:
        """Verify all hackathon deliverables and return comprehensive report"""
        
        verification_report = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "project_root": str(self.project_root),
            "total_deliverables": len(self.required_deliverables),
            "verified_count": 0,
            "failed_count": 0,
            "warnings": [],
            "errors": [],
            "deliverables": {},
            "overall_status": "unknown"
        }
        
        for deliverable_name, requirements in self.required_deliverables.items():
            print(f"🔍 Verifying {deliverable_name}...")
            
            result = self._verify_single_deliverable(deliverable_name, requirements)
            verification_report["deliverables"][deliverable_name] = result
            
            if result["status"] == "verified":
                verification_report["verified_count"] += 1
                print(f"✅ {deliverable_name}: VERIFIED")
            else:
                verification_report["failed_count"] += 1
                print(f"❌ {deliverable_name}: FAILED - {result['reason']}")
                verification_report["errors"].append(f"{deliverable_name}: {result['reason']}")
        
        # Overall status determination
        if verification_report["failed_count"] == 0:
            verification_report["overall_status"] = "ready_for_submission"
        elif verification_report["verified_count"] >= 5:  # Minimum viable deliverables
            verification_report["overall_status"] = "mostly_ready"
            verification_report["warnings"].append("Some deliverables missing but core requirements met")
        else:
            verification_report["overall_status"] = "not_ready"
            verification_report["errors"].append("Too many missing deliverables for submission")
        
        return verification_report
    
    def _verify_single_deliverable(self, name: str, requirements: Dict) -> Dict[str, any]:
        """Verify a single deliverable against its requirements"""
        
        result = {
            "name": name,
            "status": "failed",
            "reason": "",
            "details": {},
            "file_info": None
        }
        
        deliverable_path = self.project_root / requirements["path"]
        
        # Check if path exists
        if not deliverable_path.exists():
            result["reason"] = f"Path not found: {requirements['path']}"
            return result
        
        # File-based deliverable
        if deliverable_path.is_file():
            return self._verify_file_deliverable(deliverable_path, requirements, result)
        
        # Directory-based deliverable
        elif deliverable_path.is_dir():
            return self._verify_directory_deliverable(deliverable_path, requirements, result)
        
        else:
            result["reason"] = "Path exists but is neither file nor directory"
            return result
    
    def _verify_file_deliverable(self, file_path: Path, requirements: Dict, result: Dict) -> Dict:
        """Verify file-based deliverable"""
        
        # Check file size
        file_size = file_path.stat().st_size
        result["file_info"] = {
            "size": file_size,
            "path": str(file_path),
            "last_modified": file_path.stat().st_mtime
        }
        
        min_size = requirements.get("min_size", 0)
        if file_size < min_size:
            result["reason"] = f"File too small: {file_size} bytes (min: {min_size})"
            return result
        
        # Check keywords if specified
        if "keywords" in requirements:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read().lower()
                
                missing_keywords = []
                for keyword in requirements["keywords"]:
                    if keyword.lower() not in content:
                        missing_keywords.append(keyword)
                
                result["details"]["keywords_check"] = {
                    "required": requirements["keywords"],
                    "missing": missing_keywords,
                    "found_all": len(missing_keywords) == 0
                }
                
                if missing_keywords:
                    result["reason"] = f"Missing keywords: {', '.join(missing_keywords)}"
                    return result
                    
            except UnicodeDecodeError:
                result["reason"] = "File is not readable text"
                return result
        
        result["status"] = "verified"
        result["reason"] = "All checks passed"
        return result
    
    def _verify_directory_deliverable(self, dir_path: Path, requirements: Dict, result: Dict) -> Dict:
        """Verify directory-based deliverable"""
        
        # Count files with specific extensions
        files_found = []
        if "file_extensions" in requirements:
            for ext in requirements["file_extensions"]:
                files_found.extend(list(dir_path.glob(f"**/*{ext}")))
        else:
            files_found = list(dir_path.glob("**/*"))
        
        # Filter to only files
        files_found = [f for f in files_found if f.is_file()]
        
        result["file_info"] = {
            "directory": str(dir_path),
            "files_count": len(files_found),
            "files": [str(f) for f in files_found[:10]]  # Limit for readability
        }
        
        # Check minimum file count
        min_files = requirements.get("min_files", 1)
        if len(files_found) < min_files:
            result["reason"] = f"Not enough files: {len(files_found)} found (min: {min_files})"
            return result
        
        result["status"] = "verified"
        result["reason"] = f"Found {len(files_found)} files"
        return result
    
    def generate_submission_checklist(self) -> str:
        """Generate a human-readable checklist for final submission"""
        
        report = self.verify_all_deliverables()
        
        checklist = []
        checklist.append("# 🏆 HACKATHON SUBMISSION CHECKLIST")
        checklist.append(f"\n**Verification Time**: {report['timestamp']}")
        checklist.append(f"**Overall Status**: {report['overall_status'].replace('_', ' ').title()}")
        checklist.append(f"**Ready for Submission**: {'✅ YES' if report['overall_status'] == 'ready_for_submission' else '⚠️ NEEDS WORK'}")
        
        checklist.append("\n## 📋 Deliverable Status")
        
        for name, details in report["deliverables"].items():
            status_icon = "✅" if details["status"] == "verified" else "❌"
            checklist.append(f"- {status_icon} **{name.replace('_', ' ').title()}**: {details['reason']}")
        
        if report["errors"]:
            checklist.append("\n## ❌ Issues to Fix")
            for error in report["errors"]:
                checklist.append(f"- {error}")
        
        if report["warnings"]:
            checklist.append("\n## ⚠️ Warnings")
            for warning in report["warnings"]:
                checklist.append(f"- {warning}")
        
        checklist.append("\n## 🚀 Next Steps")
        if report["overall_status"] == "ready_for_submission":
            checklist.append("1. ✅ All deliverables verified - ready to submit!")
            checklist.append("2. Upload to LabLab platform")
            checklist.append("3. Submit final presentation")
        else:
            checklist.append("1. Fix missing/broken deliverables listed above")
            checklist.append("2. Re-run verification: `python3 scripts/hackathon_deliverable_verifier.py verify`")
            checklist.append("3. Repeat until all checks pass")
        
        return "\n".join(checklist)

def main():
    """CLI interface for hackathon deliverable verification"""
    import sys
    
    verifier = HackathonVerifier()
    
    if len(sys.argv) < 2:
        command = "verify"
    else:
        command = sys.argv[1]
    
    if command == "verify":
        print("🔍 Verifying hackathon deliverables...")
        print("=" * 60)
        
        report = verifier.verify_all_deliverables()
        
        print("\n" + "=" * 60)
        print(f"📊 VERIFICATION REPORT")
        print("=" * 60)
        print(f"✅ Verified: {report['verified_count']}/{report['total_deliverables']}")
        print(f"❌ Failed: {report['failed_count']}")
        print(f"🎯 Status: {report['overall_status'].replace('_', ' ').title()}")
        
        if report["overall_status"] == "ready_for_submission":
            print("\n🏆 HACKATHON READY FOR SUBMISSION! 🚀")
        else:
            print(f"\n⚠️ Needs work before submission")
        
        # Save detailed report
        report_file = Path(verifier.project_root) / "verification_report.json"
        with open(report_file, 'w') as f:
            json.dump(report, f, indent=2)
        print(f"\n📄 Detailed report saved to: {report_file}")
    
    elif command == "checklist":
        checklist = verifier.generate_submission_checklist()
        print(checklist)
        
        # Save checklist
        checklist_file = Path(verifier.project_root) / "SUBMISSION_CHECKLIST.md"
        with open(checklist_file, 'w') as f:
            f.write(checklist)
        print(f"\n📄 Checklist saved to: {checklist_file}")
    
    else:
        print("Usage: python3 hackathon_deliverable_verifier.py [verify|checklist]")
        sys.exit(1)

if __name__ == "__main__":
    main()