#!/usr/bin/env python3
"""
批量提示词处理工具
用途：批量处理和优化多个提示词
"""
import json
import sys
from datetime import datetime

class PromptBatchProcessor:
    def __init__(self):
        self.prompts = []
        self.results = []
    
    def load_prompts(self, filepath):
        """从文件加载提示词列表"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                self.prompts = json.load(f)
            return True
        except Exception as e:
            print(f"加载文件失败: {e}")
            return False
    
    def process_prompt(self, prompt):
        """处理单个提示词"""
        # 这里可以接入 AI API 进行处理
        return {
            "original": prompt,
            "optimized": f"优化后的{prompt}",
            "timestamp": datetime.now().isoformat()
        }
    
    def process_all(self):
        """批量处理所有提示词"""
        for prompt in self.prompts:
            result = self.process_prompt(prompt)
            self.results.append(result)
        return self.results
    
    def save_results(self, filepath):
        """保存结果"""
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(self.results, f, ensure_ascii=False, indent=2)
        return True

if __name__ == "__main__":
    processor = PromptBatchProcessor()
    if len(sys.argv) > 1:
        if processor.load_prompts(sys.argv[1]):
            results = processor.process_all()
            processor.save_results("results.json")
            print(f"处理完成，共处理 {len(results)} 条提示词")
    else:
        print("用法: python prompt_batch.py <输入文件.json>")
