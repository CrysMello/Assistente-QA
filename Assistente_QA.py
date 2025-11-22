import pandas as pd
import os
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import re
from datetime import datetime
import docx
import PyPDF2

class GeradorTestesGherkin:
    def __init__(self):
        self.documento_anexado = None
        self.casos_teste = []
        
    def anexar_documento(self, caminho_arquivo):
        """Anexa um documento de negócio (TXT, PDF, DOCX) para análise"""
        try:
            extensao = os.path.splitext(caminho_arquivo)[1].lower()
            
            if extensao == '.txt':
                with open(caminho_arquivo, 'r', encoding='utf-8') as file:
                    self.documento_anexado = file.read()
                    
            elif extensao == '.pdf':
                self.documento_anexado = self._ler_pdf(caminho_arquivo)
                
            elif extensao == '.docx':
                self.documento_anexado = self._ler_docx(caminho_arquivo)
                
            else:
                messagebox.showerror("Erro no upload", "Formato não suportado. Use TXT, PDF ou DOCX.")
                return False
                
            return True
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao ler arquivo: {str(e)}")
            return False
    
    def _ler_pdf(self, caminho_arquivo):
        """Lê o conteúdo de um arquivo PDF"""
        texto = ""
        try:
            with open(caminho_arquivo, 'rb') as file:
                leitor_pdf = PyPDF2.PdfReader(file)
                for pagina in leitor_pdf.pages:
                    texto += pagina.extract_text() + "\n"
        except Exception as e:
            raise Exception(f"Erro ao ler PDF: {str(e)}")
        return texto
    
    def _ler_docx(self, caminho_arquivo):
        """Lê o conteúdo de um arquivo DOCX"""
        texto = ""
        try:
            doc = docx.Document(caminho_arquivo)
            for paragrafo in doc.paragraphs:
                texto += paragrafo.text + "\n"
        except Exception as e:
            raise Exception(f"Erro ao ler DOCX: {str(e)}")
        return texto
    
    def analisar_requisitos(self):
        """Analisa o documento e extrai requisitos para gerar casos de teste"""
        if not self.documento_anexado:
            messagebox.showwarning("Aviso", "Nenhum documento anexado!")
            return []
        
        # Técnicas de teste aplicadas
        casos_gerados = []
        
        # Extrair funcionalidades principais
        funcionalidades = self._extrair_funcionalidades()
        
        for i, func in enumerate(funcionalidades):
            # Gerar casos positivos
            casos_gerados.extend(self._gerar_casos_positivos(func, i))
            
            # Gerar casos negativos
            casos_gerados.extend(self._gerar_casos_negativos(func, i))
            
            # Gerar casos de borda
            casos_gerados.extend(self._gerar_casos_borda(func, i))
        
        self.casos_teste = casos_gerados
        return casos_gerados
    
    def _extrair_funcionalidades(self):
        """Extrai funcionalidades do documento usando múltiplos padrões"""
        funcionalidades = []
        
        if not self.documento_anexado:
            return []
        
        # Padrões mais abrangentes para diferentes tipos de documentos
        padroes = [
            r'O sistema deve\s+([^\.]+)\.',
            r'O usuário deve\s+([^\.]+)\.',
            r'Deve ser possível\s+([^\.]+)\.',
            r'Funcionalidade:\s*([^\n\.]+)',
            r'Requisito:\s*([^\n\.]+)',
            r'Feature:\s*([^\n\.]+)',
            r'É necessário\s+([^\.]+)\.',
            r'Permitir\s+([^\.]+)\.',
            r'[Dd]everá\s+([^\.]+)\.',
            r'[Ss]erá\s+([^\.]+)\.'
        ]
        
        for padrao in padroes:
            matches = re.findall(padrao, self.documento_anexado, re.IGNORECASE)
            for match in matches:
                # Limpar e formatar a funcionalidade
                func = match.strip()
                if len(func) > 10 and len(func) < 200:  # Filtro de tamanho razoável
                    funcionalidades.append(func)
        
        return list(set(funcionalidades))  # Remove duplicatas
    
    def _gerar_casos_positivos(self, funcionalidade, indice):
        """Gera casos de teste positivos"""
        casos = []
        
        # Caso básico - fluxo principal
        caso_base = {
            'caso_teste': f'CT{indice+1:02d}_01 - {funcionalidade} - Fluxo Principal',
            'dado': f'Dado que o usuário está autenticado no sistema',
            'quando': f'Quando executa a funcionalidade de {funcionalidade.lower()}',
            'entao': f'Então o sistema processa a solicitação com sucesso'
        }
        casos.append(caso_base)
        
        # Caso com dados válidos
        caso_dados_validos = {
            'caso_teste': f'CT{indice+1:02d}_02 - {funcionalidade} - Dados Válidos',
            'dado': f'Dado que o usuário possui dados válidos para {funcionalidade.lower()}',
            'quando': f'Quando preenche todos os campos obrigatórios corretamente',
            'entao': f'Então o sistema aceita os dados e processa a operação'
        }
        casos.append(caso_dados_validos)
        
        return casos
    
    def _gerar_casos_negativos(self, funcionalidade, indice):
        """Gera casos de teste negativos"""
        casos = []
        
        # Caso de dados inválidos
        caso_dados_invalidos = {
            'caso_teste': f'CT{indice+1:02d}_03 - {funcionalidade} - Dados Inválidos',
            'dado': f'Dado que o usuário está na tela de {funcionalidade.lower()}',
            'quando': f'Quando insere dados inválidos ou incompletos',
            'entao': f'Então o sistema exibe mensagem de erro apropriada'
        }
        casos.append(caso_dados_invalidos)
        
        # Caso de permissão negada
        caso_permissao = {
            'caso_teste': f'CT{indice+1:02d}_04 - {funcionalidade} - Sem Permissão',
            'dado': f'Dado que o usuário não tem permissão para {funcionalidade.lower()}',
            'quando': f'Quando tenta acessar a funcionalidade',
            'entao': f'Então o sistema bloqueia o acesso e informa a restrição'
        }
        casos.append(caso_permissao)
        
        return casos
    
    def _gerar_casos_borda(self, funcionalidade, indice):
        """Gera casos de teste de borda"""
        casos = []
        
        # Caso de limite máximo
        caso_limite_max = {
            'caso_teste': f'CT{indice+1:02d}_05 - {funcionalidade} - Limite Máximo',
            'dado': f'Dado que o usuário precisa testar o limite máximo para {funcionalidade.lower()}',
            'quando': f'Quando insere o valor máximo permitido',
            'entao': f'Então o sistema aceita o valor sem erros'
        }
        casos.append(caso_limite_max)
        
        # Caso de limite mínimo
        caso_limite_min = {
            'caso_teste': f'CT{indice+1:02d}_06 - {funcionalidade} - Limite Mínimo',
            'dado': f'Dado que o usuário precisa testar o limite mínimo para {funcionalidade.lower()}',
            'quando': f'Quando insere o valor mínimo permitido',
            'entao': f'Então o sistema aceita o valor sem erros'
        }
        casos.append(caso_limite_min)
        
        return casos
    
    def exportar_excel(self, caminho_saida):
        """Exporta os casos de teste para Excel"""
        if not self.casos_teste:
            messagebox.showwarning("Aviso", "Nenhum caso de teste gerado!")
            return False
        
        try:
            # Criar DataFrame com a ordem especificada
            df = pd.DataFrame(self.casos_teste)
            
            # Garantir a ordem das colunas
            colunas_ordenadas = ['caso_teste', 'dado', 'quando', 'entao']
            df = df[colunas_ordenadas]
            
            # Exportar para Excel
            with pd.ExcelWriter(caminho_saida, engine='openpyxl') as writer:
                df.to_excel(writer, sheet_name='Casos_Teste_Gherkin', index=False)
                
                # Ajustar largura das colunas
                worksheet = writer.sheets['Casos_Teste_Gherkin']
                worksheet.column_dimensions['A'].width = 40  # caso_teste
                worksheet.column_dimensions['B'].width = 50  # dado
                worksheet.column_dimensions['C'].width = 50  # quando
                worksheet.column_dimensions['D'].width = 50  # entao
            
            return True
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao exportar Excel: {str(e)}")
            return False

class InterfaceGrafica:
    def __init__(self, root):
        self.root = root
        self.root.title("Assistente QA")
        self.root.geometry("800x600")
        
        self.gerador = GeradorTestesGherkin()
        
        self.criar_interface()
    
    def criar_interface(self):
        # Frame principal
        main_frame = tk.Frame(self.root, padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Título
        titulo = tk.Label(main_frame, text="Gerador de Casos de Teste Gherkin", 
                         font=("Arial", 16, "bold"))
        titulo.pack(pady=10)
        
        # Subtítulo com formatos suportados
        subtitulo = tk.Label(main_frame, text="Suporta: TXT, PDF, DOCX", 
                           font=("Arial", 10), fg="green")
        subtitulo.pack(pady=5)
        
        # Frame para anexar documento
        frame_anexo = tk.LabelFrame(main_frame, text="Anexar Documento de Negócio", padx=10, pady=10)
        frame_anexo.pack(fill=tk.X, pady=10)
        
        btn_anexar = tk.Button(frame_anexo, text="Selecionar Documento (TXT/PDF/DOCX)", 
                              command=self.selecionar_documento, bg="#2196F3", fg="white")
        btn_anexar.pack(pady=5)
        
        self.label_arquivo = tk.Label(frame_anexo, text="Nenhum arquivo selecionado", 
                                     fg="gray")
        self.label_arquivo.pack()
        
        # Frame para visualização do documento
        frame_doc = tk.LabelFrame(main_frame, text="Pré-visualização do Documento", padx=10, pady=10)
        frame_doc.pack(fill=tk.BOTH, expand=True, pady=10)
        
        self.texto_documento = scrolledtext.ScrolledText(frame_doc, height=10)
        self.texto_documento.pack(fill=tk.BOTH, expand=True)
        
        # Frame para botões de ação
        frame_acoes = tk.Frame(main_frame)
        frame_acoes.pack(fill=tk.X, pady=10)
        
        btn_gerar = tk.Button(frame_acoes, text="Gerar Casos de Teste", 
                             command=self.gerar_casos_teste, bg="#4CAF50", fg="white")
        btn_gerar.pack(side=tk.LEFT, padx=5)
        
        btn_exportar = tk.Button(frame_acoes, text="Exportar para Excel", 
                               command=self.exportar_excel, bg="#FF9800", fg="white")
        btn_exportar.pack(side=tk.LEFT, padx=5)
        
        btn_limpar = tk.Button(frame_acoes, text="Limpar", 
                              command=self.limpar_interface)
        btn_limpar.pack(side=tk.LEFT, padx=5)
        
        # Status #QACrys
        self.label_status = tk.Label(main_frame, text="Pronto para usar", fg="blue")
        self.label_status.pack(pady=5)
    
    def selecionar_documento(self):
        caminho = filedialog.askopenfilename(
            title="Selecionar Documento de Negócio",
            filetypes=[
                ("Documentos", "*.txt *.pdf *.docx"),
                ("Text files", "*.txt"),
                ("PDF files", "*.pdf"),
                ("Word files", "*.docx"),
                ("All files", "*.*")
            ]
        )
        
        if caminho:
            if self.gerador.anexar_documento(caminho):
                nome_arquivo = os.path.basename(caminho)
                self.label_arquivo.config(text=f"Arquivo: {nome_arquivo}")
                self.label_status.config(text=f"Documento '{nome_arquivo}' carregado com sucesso!")
                
                # Mostrar pré-visualização (primeiros 1500 caracteres)
                self.texto_documento.delete(1.0, tk.END)
                preview = self.gerador.documento_anexado[:1500]
                if len(self.gerador.documento_anexado) > 1500:
                    preview += "...\n\n[Documento truncado para visualização]"
                self.texto_documento.insert(1.0, preview)
    
    def gerar_casos_teste(self):
        casos = self.gerador.analisar_requisitos()
        if casos:
            self.label_status.config(text=f"{len(casos)} casos de teste gerados com sucesso!")
            messagebox.showinfo("Sucesso", f"{len(casos)} casos de teste gerados!")
            
            # Mostrar casos gerados na interface
            self.mostrar_casos_gerados(casos)
        else:
            messagebox.showwarning("Aviso", "Nenhum caso de teste foi gerado. Verifique o documento.")
    
    def mostrar_casos_gerados(self, casos):
        # Limpar e mostrar casos na área de texto
        self.texto_documento.delete(1.0, tk.END)
        self.texto_documento.insert(tk.END, "=== CASOS DE TESTE GERADOS ===\n\n")
        
        for i, caso in enumerate(casos, 1):
            self.texto_documento.insert(tk.END, f"{i}. {caso['caso_teste']}\n")
            self.texto_documento.insert(tk.END, f"   Dado: {caso['dado']}\n")
            self.texto_documento.insert(tk.END, f"   Quando: {caso['quando']}\n")
            self.texto_documento.insert(tk.END, f"   Então: {caso['entao']}\n\n")
    
    def exportar_excel(self):
        if not self.gerador.casos_teste:
            messagebox.showwarning("Aviso", "Gere os casos de teste primeiro!")
            return
        
        caminho = filedialog.asksaveasfilename(
            title="Salvar Casos de Teste",
            defaultextension=".xlsx",
            filetypes=[("Excel files", "*.xlsx")]
        )
        
        if caminho:
            if self.gerador.exportar_excel(caminho):
                messagebox.showinfo("Sucesso", f"Arquivo Excel salvo em: {caminho}")
                self.label_status.config(text=f"Excel exportado: {os.path.basename(caminho)}")
    
    def limpar_interface(self):
        self.gerador = GeradorTestesGherkin()
        self.label_arquivo.config(text="Nenhum arquivo selecionado")
        self.texto_documento.delete(1.0, tk.END)
        self.label_status.config(text="Pronto para usar")

def main():
    root = tk.Tk()
    app = InterfaceGrafica(root)
    root.mainloop()

if __name__ == "__main__":
    main()