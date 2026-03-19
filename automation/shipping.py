#!/usr/bin/env python3
"""
自动发货系统 - AI提示词工具箱
检测打赏并自动发送模板
"""

import os
import time
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# 配置 (需要用户自己填写)
CONFIG = {
    "smtp_server": "smtp.gmail.com",  # 或 smtp.qq.com
    "smtp_port": 587,
    "email": "your-email@gmail.com",
    "password": "your-app-password",  # 不是登录密码，是应用密码
    "templates_dir": "./templates"
}

def send_template(email, template_type="basic"):
    """发送模板到用户邮箱"""
    try:
        msg = MIMEMultipart()
        msg['From'] = CONFIG["email"]
        msg['To'] = email
        msg['Subject'] = "🎁 您的AI提示词模板已发送"
        
        # 读取模板内容
        template_path = f"{CONFIG['templates_dir']}/{template_type}"
        
        body = f"""
您好！感谢您的支持！🎉

您选择的是 {template_type} 模板包。

模板文件已发送到您的邮箱附件中。

如有任何问题，请回复此邮件。

---
AI提示词工具箱
        """
        
        msg.attach(MIMEText(body, 'plain'))
        
        # 发送邮件
        server = smtplib.SMTP(CONFIG["smtp_server"], CONFIG["smtp_port"])
        server.starttls()
        server.login(CONFIG["email"], CONFIG["password"])
        server.sendmail(CONFIG["email"], email, msg.as_string())
        server.quit()
        
        print(f"✅ 模板已发送到 {email}")
        return True
    except Exception as e:
        print(f"❌ 发送失败: {e}")
        return False

def check_payments():
    """
    检查打赏/支付平台的通知
    这是一个示例函数，实际需要根据平台API实现
    
    支持的平台:
    - 爱发电: https://afdian.net/developer/api
    - Buy Me a Coffee: https://buymeacoffee.com/api
    - Patreon: https://www.patreon.com/api
    """
    print("🔍 检查新的支付...")
    # TODO: 实现实际的支付检测逻辑
    pass

def main():
    print("🤖 自动发货系统启动")
    print("=" * 40)
    
    # 示例：手动发送模板
    # send_template("customer@example.com", "basic")
    
    print("\n📝 请配置以下内容:")
    print("1. 在爱发电创建打赏页面: https://afdian.net")
    print("2. 在 Buy Me a Coffee 创建: https://buymeacoffee.com")
    print("3. 配置邮箱SMTP设置（见本文件顶部）")
    print("4. 设置定时任务定期调用 check_payments()")
    print("\n详细说明请参考 AUTOMATION.md")

if __name__ == "__main__":
    main()