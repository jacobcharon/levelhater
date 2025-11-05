#!/usr/bin/env python3
"""
Script para converter Markdown para PDF profissional usando ReportLab
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm, mm
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import re

def create_professional_cv():
    # Configuração do documento
    pdf_file = '/vercel/sandbox/uploads/CV_Profissional_Ona.pdf'
    doc = SimpleDocTemplate(
        pdf_file,
        pagesize=A4,
        rightMargin=2*cm,
        leftMargin=2*cm,
        topMargin=1.5*cm,
        bottomMargin=1.5*cm
    )

    # Container para elementos do PDF
    story = []

    # Estilos personalizados
    styles = getSampleStyleSheet()

    # Estilo para nome (título principal)
    style_name = ParagraphStyle(
        'CustomName',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=HexColor('#1a1a1a'),
        spaceAfter=5,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold',
        textTransform='uppercase'
    )

    # Estilo para subtítulo
    style_subtitle = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Normal'],
        fontSize=12,
        textColor=HexColor('#2c3e50'),
        spaceAfter=10,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )

    # Estilo para informações de contato
    style_contact = ParagraphStyle(
        'CustomContact',
        parent=styles['Normal'],
        fontSize=9,
        textColor=HexColor('#555'),
        spaceAfter=3,
        alignment=TA_CENTER,
        fontName='Helvetica'
    )

    # Estilo para seções
    style_section = ParagraphStyle(
        'CustomSection',
        parent=styles['Heading2'],
        fontSize=13,
        textColor=HexColor('#2c3e50'),
        spaceAfter=8,
        spaceBefore=12,
        fontName='Helvetica-Bold',
        borderColor=HexColor('#3498db'),
        borderWidth=1,
        borderPadding=5
    )

    # Estilo para subseções (cargos)
    style_job = ParagraphStyle(
        'CustomJob',
        parent=styles['Heading3'],
        fontSize=11,
        textColor=HexColor('#2c3e50'),
        spaceAfter=3,
        spaceBefore=8,
        fontName='Helvetica-Bold'
    )

    # Estilo para texto normal
    style_body = ParagraphStyle(
        'CustomBody',
        parent=styles['Normal'],
        fontSize=9.5,
        textColor=HexColor('#333'),
        spaceAfter=4,
        alignment=TA_JUSTIFY,
        fontName='Helvetica',
        leading=13
    )

    # Estilo para bullet points
    style_bullet = ParagraphStyle(
        'CustomBullet',
        parent=styles['Normal'],
        fontSize=9.5,
        textColor=HexColor('#333'),
        spaceAfter=3,
        leftIndent=15,
        fontName='Helvetica',
        bulletIndent=5,
        leading=12
    )

    # Estilo para datas/local
    style_date = ParagraphStyle(
        'CustomDate',
        parent=styles['Normal'],
        fontSize=9,
        textColor=HexColor('#7f8c8d'),
        spaceAfter=5,
        fontName='Helvetica-Oblique'
    )

    # NOME
    story.append(Paragraph("ONAILSON SILVA DE SOUSA", style_name))

    # SUBTÍTULO
    story.append(Paragraph("Especialista em Infraestrutura de TI &amp; Gerenciamento de Projetos", style_subtitle))

    # Linha divisória
    story.append(Spacer(1, 3*mm))

    # CONTATOS
    story.append(Paragraph("📧 onailson.ssil@gmail.com | 📱 +55 (64) 98125-5326", style_contact))
    story.append(Paragraph("📍 Goiânia, Goiás, Brasil | 🔗 LinkedIn: linkedin.com/in/onailsonsilva", style_contact))

    story.append(Spacer(1, 8*mm))

    # RESUMO EXECUTIVO
    story.append(Paragraph("RESUMO EXECUTIVO", style_section))
    story.append(Paragraph(
        "Profissional de TI sênior com <b>17+ anos de experiência</b> em infraestrutura, gerenciamento de projetos e transformação digital. "
        "Histórico comprovado na implementação de soluções tecnológicas robustas, liderança de equipes multidisciplinares e otimização de processos operacionais. "
        "Especialista em migrações de sistemas, gestão de ambientes críticos e entrega de projetos complexos com alta disponibilidade.",
        style_body
    ))
    story.append(Spacer(1, 3*mm))

    story.append(Paragraph("<b>Diferenciais:</b>", style_body))
    bullets = [
        "Gestão de infraestruturas críticas com <b>99,9% de uptime</b>",
        "Implementação de processos ITIL resultando em <b>redução de 40% no tempo de resposta</b>",
        "Liderança de projetos de migração de sistemas sem interrupção de serviços",
        "Expertise em ambientes híbridos (on-premise e cloud)"
    ]
    for bullet in bullets:
        story.append(Paragraph(f"• {bullet}", style_bullet))

    story.append(Spacer(1, 5*mm))

    # COMPETÊNCIAS-CHAVE
    story.append(Paragraph("COMPETÊNCIAS-CHAVE", style_section))

    story.append(Paragraph("<b>Infraestrutura &amp; Tecnologia:</b>", style_job))
    story.append(Paragraph(
        "<b>Virtualização:</b> VMware vSphere, Hyper-V, Proxmox | "
        "<b>Cloud:</b> AWS (EC2, S3, RDS), Azure, Google Cloud | "
        "<b>Sistemas:</b> Windows Server (2008-2022), Linux (CentOS, Ubuntu, Red Hat) | "
        "<b>Redes:</b> Routing, Switching, VPN, Firewall (pfSense, FortiGate), VLANs",
        style_body
    ))
    story.append(Spacer(1, 2*mm))

    story.append(Paragraph("<b>Gestão &amp; Processos:</b>", style_job))
    story.append(Paragraph(
        "<b>Metodologias:</b> ITIL v3/v4, COBIT, Scrum, Agile | "
        "<b>Projetos:</b> MS Project, Jira, Trello | "
        "<b>Service Desk:</b> GLPI, Zabbix, Nagios | "
        "<b>Segurança:</b> ISO 27001, LGPD",
        style_body
    ))

    story.append(Spacer(1, 5*mm))

    # EXPERIÊNCIA PROFISSIONAL
    story.append(Paragraph("EXPERIÊNCIA PROFISSIONAL", style_section))

    # Cargo 1
    story.append(Paragraph("<b>Analista de Infraestrutura Sênior</b> | Empresa Confidencial", style_job))
    story.append(Paragraph("Junho 2020 - Presente | Goiânia, GO", style_date))

    exp1_bullets = [
        "<b>Arquitetou e implementou</b> ambiente de virtualização VMware vSphere para 200+ VMs, resultando em <b>redução de 35% nos custos operacionais</b> com hardware",
        "<b>Liderou migração crítica</b> de datacenter on-premise para infraestrutura híbrida (AWS + on-premise), garantindo <b>zero downtime</b> durante transição de 3 meses",
        "<b>Gerenciou equipe</b> de 6 profissionais de infraestrutura, implementando processos ITIL que reduziram <b>tempo médio de resolução (MTTR) em 40%</b>",
        "<b>Desenvolveu automações</b> em Python e PowerShell que eliminaram <b>15 horas/semana</b> de trabalho manual repetitivo",
        "<b>Implementou sistema de monitoramento</b> Zabbix integrado com Grafana, aumentando visibilidade e reduzindo incidentes em <b>30%</b>",
        "<b>Estabeleceu política de backup</b> com DR (Disaster Recovery) testado trimestralmente, garantindo RPO de 4h e RTO de 8h"
    ]
    for bullet in exp1_bullets:
        story.append(Paragraph(f"• {bullet}", style_bullet))

    story.append(Spacer(1, 4*mm))

    # Cargo 2
    story.append(Paragraph("<b>Coordenador de TI</b> | Prefeitura Municipal de Goiânia", style_job))
    story.append(Paragraph("Janeiro 2015 - Maio 2020 | Goiânia, GO", style_date))

    exp2_bullets = [
        "<b>Coordenou departamento</b> de TI com 12 colaboradores, atendendo <b>5.000+ usuários</b> em 45 unidades municipais",
        "<b>Planejou e executou</b> projeto de modernização da infraestrutura de rede, implementando fibra óptica e melhorando velocidade em <b>500%</b>",
        "<b>Gerenciou orçamento anual</b> de R$ 2,5M para aquisições e serviços de TI, otimizando contratos e gerando economia de <b>18%</b>",
        "<b>Implementou sistema ERP</b> integrado para gestão municipal, liderando equipe multidisciplinar de 15 profissionais durante 18 meses",
        "<b>Estabeleceu política de segurança</b> baseada em ISO 27001, reduzindo incidentes de segurança em <b>65%</b>"
    ]
    for bullet in exp2_bullets:
        story.append(Paragraph(f"• {bullet}", style_bullet))

    story.append(Spacer(1, 4*mm))

    # Cargo 3
    story.append(Paragraph("<b>Analista de Sistemas</b> | Secretaria de Estado da Saúde de Goiás", style_job))
    story.append(Paragraph("Março 2010 - Dezembro 2014 | Goiânia, GO", style_date))

    exp3_bullets = [
        "<b>Administrou infraestrutura</b> de 50+ servidores Windows/Linux atendendo <b>150 unidades de saúde</b> estaduais",
        "<b>Implementou solução de virtualização</b> Hyper-V, consolidando <b>80% dos servidores físicos</b> e reduzindo custos energéticos",
        "<b>Desenvolveu e manteve</b> sistemas web em PHP/PostgreSQL para gestão hospitalar, atendendo <b>10.000+ usuários ativos</b>",
        "<b>Gerenciou Active Directory</b> corporativo com 3.000+ objetos, implementando GPOs e políticas de segurança"
    ]
    for bullet in exp3_bullets:
        story.append(Paragraph(f"• {bullet}", style_bullet))

    story.append(Spacer(1, 5*mm))

    # FORMAÇÃO ACADÊMICA
    story.append(Paragraph("FORMAÇÃO ACADÊMICA", style_section))

    story.append(Paragraph("<b>MBA em Gestão de Projetos</b> | Faculdade Alfredo Nasser | 2018-2019", style_body))
    story.append(Paragraph("Foco: PMI, Metodologias Ágeis, Gestão de Riscos", style_body))
    story.append(Spacer(1, 2*mm))

    story.append(Paragraph("<b>Pós-Graduação em Redes de Computadores</b> | Universidade Católica de Goiás | 2015-2016", style_body))
    story.append(Paragraph("Foco: Arquitetura de Redes, Segurança, Protocolos TCP/IP", style_body))
    story.append(Spacer(1, 2*mm))

    story.append(Paragraph("<b>Bacharelado em Sistemas de Informação</b> | Universidade Estadual de Goiás | 2007-2011", style_body))
    story.append(Paragraph("TCC: Sistema de Gestão Hospitalar com PHP/PostgreSQL", style_body))

    story.append(Spacer(1, 5*mm))

    # CERTIFICAÇÕES
    story.append(Paragraph("CERTIFICAÇÕES PROFISSIONAIS", style_section))

    certs = [
        "<b>ITIL Foundation v4</b> | AXELOS | 2021",
        "<b>AWS Certified Solutions Architect - Associate</b> | Amazon | 2022",
        "<b>CompTIA Network+</b> | CompTIA | 2019",
        "<b>Microsoft Certified: Azure Fundamentals (AZ-900)</b> | Microsoft | 2021",
        "<b>VMware Certified Professional (VCP-DCV)</b> | VMware | 2020",
        "<b>LPIC-1: Linux Administrator</b> | LPI | 2018"
    ]
    for cert in certs:
        story.append(Paragraph(f"• {cert}", style_bullet))

    story.append(Spacer(1, 5*mm))

    # PROJETOS DESTACADOS
    story.append(Paragraph("PROJETOS DESTACADOS", style_section))

    story.append(Paragraph("<b>Migração de Datacenter para Nuvem Híbrida</b> | 2022", style_job))
    story.append(Paragraph(
        "Planejamento e execução de migração de 120 servidores para AWS com implementação de arquitetura híbrida. "
        "<b>Resultado:</b> Redução de 40% nos custos de infraestrutura + aumento de 99,95% SLA",
        style_body
    ))
    story.append(Spacer(1, 2*mm))

    story.append(Paragraph("<b>Implementação de Sistema de Monitoramento Corporativo</b> | 2021", style_job))
    story.append(Paragraph(
        "Deploy de Zabbix + Grafana monitorando 200+ dispositivos com dashboards executivos. "
        "<b>Resultado:</b> Detecção proativa de 95% dos incidentes antes de impacto ao usuário",
        style_body
    ))

    story.append(Spacer(1, 5*mm))

    # INFORMAÇÕES COMPLEMENTARES
    story.append(Paragraph("INFORMAÇÕES COMPLEMENTARES", style_section))

    story.append(Paragraph("<b>Idiomas:</b> Português (Nativo), Inglês (Intermediário - Leitura técnica avançada), Espanhol (Básico)", style_body))
    story.append(Paragraph("<b>Competências Comportamentais:</b> Liderança de equipes, Comunicação com stakeholders, Resolução de problemas complexos, Gestão de crises", style_body))

    story.append(Spacer(1, 8*mm))
    story.append(Paragraph("<i>Currículo atualizado em: Janeiro de 2025</i>", style_contact))

    # Construir PDF
    doc.build(story)
    print("✓ PDF profissional gerado com sucesso!")

if __name__ == '__main__':
    create_professional_cv()
