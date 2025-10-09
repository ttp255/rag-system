const chatArea = document.getElementById('chatArea');
const messageInput = document.getElementById('messageInput');
const sendButton = document.getElementById('sendButton');
const fileInput = document.getElementById('fileInput');
const waitingIndicator = document.getElementById('waitingIndicator');

// Hàm thêm tin nhắn vào khu vực chat
function addMessage(text, sender) {
  const messageDiv = document.createElement('div');
  messageDiv.className = `mb-4 flex ${sender === 'user' ? 'justify-end' : 'justify-start'}`;
  messageDiv.innerHTML = `
    <div class="max-w-xs p-3 rounded-lg ${
      sender === 'user' ? 'bg-blue-500 text-white' : 'bg-gray-200 text-black'
    }">
      ${text}
    </div>
  `;
  chatArea.insertBefore(messageDiv, waitingIndicator); // Thêm tin nhắn trước waiting indicator
  chatArea.scrollTop = chatArea.scrollHeight; // Cuộn xuống tin nhắn mới nhất
}

// Hàm hiển thị hiệu ứng waiting
function showWaiting() {
  waitingIndicator.classList.remove('hidden');
  chatArea.scrollTop = chatArea.scrollHeight;
}

// Hàm ẩn hiệu ứng waiting
function hideWaiting() {
  waitingIndicator.classList.add('hidden');
}

// Tin nhắn giới thiệu từ chatbot khi khởi tạo
document.addEventListener('DOMContentLoaded', () => {
  const introMessage = `Hello! I am Chatbot, created to support you. 
  You can send me a message to chat or upload a file for me to analyze and help you make sense it. Let's get started! 😀`;
  addMessage(introMessage, 'bot');
});

// Xử lý gửi tin nhắn bằng nút Gửi
sendButton.addEventListener('click', async () => {
  const text = messageInput.value.trim();
  if (text) {
    addMessage(text, 'user');
    messageInput.value = '';
    showWaiting();
    try {
      const response = await fetch('/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text })
      });
      if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);
      const data = await response.json();
      hideWaiting();
      addMessage(data.response, 'bot'); // Hiển thị phản hồi từ server
    } catch (error) {
      console.error('Error sending message to /chat:', error);
      hideWaiting();
      addMessage('Error when sending message 😢', 'bot');
    }
  }
});

// Xử lý nhấn phím Enter để gửi tin nhắn
messageInput.addEventListener('keypress', async (e) => {
  if (e.key === 'Enter') {
    const text = messageInput.value.trim();
    if (text) {
      addMessage(text, 'user');
      messageInput.value = '';
      showWaiting();
      try {
        const response = await fetch('/chat', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ text })
        });
        if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);
        const data = await response.json();
        hideWaiting();
        addMessage(data.response, 'bot'); // Hiển thị phản hồi từ server
      } catch (error) {
        console.error('Error sending message to /chat:', error);
        hideWaiting();
        addMessage('Error sending messages 😢', 'bot');
      }
    }
  }
});

// Xử lý upload file
fileInput.addEventListener('change', async (event) => {
  const file = event.target.files[0];
  if (file) {
    addMessage(`Upload: ${file.name}.... 🚀`, 'user');
    const formData = new FormData();
    formData.append('file', file);
    showWaiting();
    try {
      const response = await fetch('/upload', {
        method: 'POST',
        body: formData
      });
      if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);
      const data = await response.json();
      hideWaiting();
      addMessage(data.response, 'bot'); // Hiển thị phản hồi từ server
    } catch (error) {
      console.error('Error uploading file to /upload:', error);
      hideWaiting();
      addMessage('Error uploading file 😢', 'bot');
    }
    fileInput.value = ''; // Reset input file
  }
});