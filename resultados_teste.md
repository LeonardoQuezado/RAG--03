# 📊 Resultados dos Testes - RAG Acessibilidade

## 🎯 Objetivo

Comparar as respostas do RAG com Ollama vs ChatGPT/Gemini

---

## Teste 1: Geração de código Android

**Prompt:**
```
Crie uma tela de login acessível em Kotlin
```

**Resposta RAG + Ollama:**
```
Aqui está um exemplo simples de como criar uma tela de login acessível com Kotlin, utilizando o Android SDK:

**LoginScreen.kt**
```kotlin
import android.os.Bundle
import android.view.View
import androidx.appcompat.app.AppCompatActivity
import android.widget.Button
import android.widget.EditText

class LoginScreen : AppCompatActivity() {

    private lateinit var etUsername: EditText
    private lateinit var etPassword: EditText
    private lateinit var btnLogin: Button

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_login)

        etUsername = findViewById(R.id.et_username)
        etPassword = findViewById(R.id.et_password)
        btnLogin = findViewById(R.id.btn_login)

        btnLogin.setOnClickListener {
            // Processar o login aqui
            val username = etUsername.text.toString()
            val password = etPassword.text.toString()

            if (username != "admin" || password != "password") {
                Toast.makeText(this, "Invalid credentials", Toast.LENGTH_SHORT).show()
            } else {
                // Acessar a tela de menu ou roteador
                val roteador = findViewById<Button>(R.id.btn_roteador)
                roteador.setOnClickListener {
                    // Processar ação aqui
                }
            }
        }
    }
}
```
**activity_login.xml**
```xml
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical">

    <EditText
        android:id="@+id/et_username"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:hint="Usuario" />

    <EditText
        android:id="@+id/et_password"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:hint="Senha" />

    <Button
        android:id="@+id/btn_login"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:text="Entrar" />
</LinearLayout>
```
**activity_main.xml**
```xml
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent">

    <com.example.login.LoginScreen />

</LinearLayout>
```
Neste exemplo, a tela de login tem dois campos de entrada (username e password) com a habilidade "entrar" no botão. Quando o usuário digitá-los corretamente, um alerta com "Invalid credentials" aparece.

**Modificação para acessibilidade**

Para tornar essa tela acessível, é necessário adicionar elementos de acesso à interface do usuário (AIIU) e implementar os padrões de acessibilidade da W3C. Aqui estão algumas modificações:

* Adicione ` accessibilityEnabled` ao campo de entrada:
```kotlin
android:accessibilityEnabled = true
```
* Adicione um botão com a acessibilidade:
```xml
<Button
    android:id="@+id/btn_login"
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:text="Entrar" />
```

* Implemente os padrões de acessibilidade da W3C no campo de entrada e no botão:
```kotlin
// Implementando o padrão de validação de texto de usuário
private fun validateUsername(username: String): Boolean {
    // Implementar a validação de texto do usuário aqui
    return true
}

private fun validatePassword(password: String): Boolean {
    // Implementar a validação da senha aqui
    return true
}
```

**Avaliação**

Para avaliar se essa tela é acessível, você pode usar os seguintes recursos:

* Aprendizado de Máquina de Accesibilidade (Accessibility) do Google:
 + `AccessibilityTest` para testar a acessibilidade da tela.
 + `AccessibilityNodeManager` para gerenciar os nodos de acesso à interface.

Aguardo sua sugestão ou feedback sobre como melhorar ainda mais o acesso à interface!
```

**Resposta ChatGPT:**
```
[Cole aqui a resposta do ChatGPT]
```

**Resposta Gemini:**
```
[Cole aqui a resposta do Gemini]
```

---

## Teste 2: Geração de código iOS

**Prompt:**
```
Crie um botão de salvar acessível em Swift
```

**Resposta RAG + Ollama:**
```
Aqui está um exemplo simples de como criar um botão de salvar (ou botão "salvar" ou "salvar e sair") no Swift:

```swift
import UIKit

class ViewController: UIViewController {

    let salvarBotao = UIButton()
    
    override func viewDidLoad() {
        super.viewDidLoad()
        
        // Configuração do botão
        salvarBotao.setTitle("Salvar", for: .normal)
        salvarBotao.backgroundColor = .systemBlue
        
        // Adiciona o botão ao centro da view
        salvaPosition(x: view.bounds.width / 2, y: view.bounds.height / 2)
        
        // Adiciona o botão ao grupo de controles
        saveGroup.add(salvarBotao, for: .normal)
    }
    
    func salvaPosition(x: CGFloat, y: CGFloat) {
        let rect = CGRect(x: x, y: y, width: 200, height: 40)
        
        // Constrói a view do botão
        salvarBotao.frame = rect
        
        // Adiciona o botão ao grupo de controles
        saveGroup.add(salvarBotao, for: .normal)
    }
    
    @IBOutlet weak var saveGroup: UIButtonGroup!
}
```

Neste exemplo, criamos um botão de salvar com uma configuração inicial e adicionamo-lo à view. A ideia é criar um grupo de controles que o botão pode se encaixar, assim facilitando a utilização do botão.

Para adicionar o botão ao grupo de controles, usamos a função `add(salvarBotao, for:)` da `UIButtonGroup`. Isso adiciona o botão ao grupo de controles especificado para a operação normal (por exemplo, salvar) e permite que ele seja manipulado facilmente.

A ideia é criar um botão "salvador" com uma configuração inicial simples, pois isso facilitaria a utilização do botão.
```

**Resposta ChatGPT:**
```
[Cole aqui a resposta do ChatGPT]
```

**Resposta Gemini:**
```
[Cole aqui a resposta do Gemini]
```

---

## Teste 3: Pergunta conceitual

**Prompt:**
```
Qual o contraste mínimo para texto em apps mobile?
```

**Resposta RAG + Ollama:**
```
O contraste mínimo recomendado para texto em aplicativos móveis varia de acordo com as diretrizes do Google, mas geralmente é considerado quando os detalhes da fonte são:

*   1.ª ordem: 3-4px (ou 20-24% do tamanho total da fonte)
*   2.ª ordem: 0,8-1,2pX (ou 40-60% do tamanho total da fonte)

Essas diretrizes são para garantir que os textos sejam visíveis mesmo contra fundos de cor vibrantes ou de cores saturadas.

**Exemplo:** Em iOS 14, a proporção recomendada de contraste do texto é:

*   1.ª ordem: 3-4px
*   2.ª ordem: 0,8-1,2pX
```

**Resposta ChatGPT:**
```
[Cole aqui a resposta do ChatGPT]
```

**Resposta Gemini:**
```
[Cole aqui a resposta do Gemini]
```

---

## Teste 4: Lista de boas práticas

**Prompt:**
```
Liste 5 práticas essenciais de acessibilidade mobile
```

**Resposta RAG + Ollama:**
```
Aqui estão cinco práticas essenciais para a acessibilidade móvel:

1. **Sistema operacional compatível**: Certifique-se de que o sistema operacional do dispositivo seja compatível com as necessidades de acessibilidade, como o Windows Defender Accessibility ou o Android Accessibility.

2. **Configuração de tela adaptável**: Configure a tela do dispositivo para ser adaptável às necessidades de diferentes pessoas com deficiência visual, incluindo ajustes de som e brightness.

3. **Ferramentas de teclado assistente**: Inclua ferramentas de teclado assistente, como o Assistente de Teclado de Windows ou o Assistente de Teclado de Android, que podem ajudar a acessar as funcionalidades do dispositivo.

4. **Aplicativos de navegação e gerenciamento de conteúdo**: Forneça acesso fácil aos aplicativos de navegação e gerenciamento de conteúdo, como o Google Maps ou o Flipboard, que podem ser úteis para pessoas com deficiência visual.

5. **Acessibilidade no aplicativo da aplicação favorita**: Certifique-se de que a aplicação favorita tenha uma configuração de acessibilidade adequada e que os recursos sejam configurados corretamente, como o uso de cores visuais claras ou a localização de elementos em um tom mais claro.
```

**Resposta ChatGPT:**
```
[Cole aqui a resposta do ChatGPT]
```

**Resposta Gemini:**
```
[Cole aqui a resposta do Gemini]
```

---

## Teste 5: Conceito específico

**Prompt:**
```
O que é contentDescription no Android?
```

**Resposta RAG + Ollama:**
```
No Android, a `contentDescription` é um atributo de texto que define uma descrição visual para um elemento do layout. É utilizado por acessorios como o sistema operacional ou aplicativos third-party para fornecer informações detalhadas sobre o conteúdo de um elemento.

A `contentDescription` serve como um identificador único para cada elemento no layout, permitindo que os sistemas operacionais e aplicativos possam entender a estrutura e o significado dos elementos na tela. Isso é especialmente útil em aplicações com muitos elementos do layout complexos, onde precisamos de uma descrição detalhada para navegar ou gerenciar o conteúdo.

A `contentDescription` pode conter informações como:

- Descrição textual do elemento
- Tipo de elemento (por exemplo, botão, label, texto, etc.)
- Localização no layout (posicionamento x e y)
- Tipo de controle (por exemplo, botão, campo de texto, button, etc.)

Em alguns casos, a `contentDescription` também pode ser utilizada para fornecer informações de acesso ao elemento, como por exemplo:

- Atribuir uma função específica ao elemento (por exemplo, para detectar que é um botão)
- Utilizar em scripts JavaScript ou Java para manipular o layout e os elementos do objeto.

É importante notar que a `contentDescription` deve ser concisa e representativa da descrição do elemento.
```

**Resposta ChatGPT:**
```
[Cole aqui a resposta do ChatGPT]
```

**Resposta Gemini:**
```
[Cole aqui a resposta do Gemini]
```

---

