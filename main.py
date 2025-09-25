import pygame
import sys
import random

# Khởi tạo pygame
pygame.init()
WIDTH, HEIGHT = 1280, 720
screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("Ai là triệu phú")
font = pygame.font.Font("DejaVuSans.ttf", 24)
clock = pygame.time.Clock()

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (70, 130, 180)
GRAY = (200, 200, 200)

class Question:
    def __init__(self, text, choices, answer):
        self.text = text
        self.choices = choices
        self.answer = answer
        self.buttons = []


    def check_click(self, pos):
        for rect, key in self.buttons:
            if rect.collidepoint(pos):
                return key
            

    def draw(self, screen):
        screen.fill(WHITE)
        # Vẽ câu hỏi
        question_surf = font.render(self.text, True, BLACK)
        screen.blit(question_surf, (50, 50))

        self.buttons = []  # Reset mỗi lần vẽ
        positions = {
            "A": (100, 150),
            "B": (420, 150),
            "C": (100, 250),
            "D": (420, 250),
        }

        for key in ["A", "B", "C", "D"]:
            text = f"{key}. {self.choices.get(key, '')}"
            rect = pygame.Rect(positions[key][0], positions[key][1], 280, 60)
            pygame.draw.rect(screen, BLUE, rect)
            label = font.render(text, True, WHITE)
            screen.blit(label, (positions[key][0] + 10, positions[key][1] + 15))
            self.buttons.append((rect, key))



def load_questions_from_file(filename):
    questions = []
    with open(filename, "r", encoding="utf-8") as f:
        lines = f.read().strip().split("\n\n")  # Tách theo mỗi khối câu hỏi

    for block in lines:
        lines = block.strip().split("\n")
        q_text = lines[0].replace("Câu hỏi: ", "").strip()
        choices = {
            line[0]: line[3:].strip()
            for line in lines[1:5] if line[1:3] == ": "
        }
        answer_line = [line for line in lines if line.startswith("Đáp án:")]
        answer = answer_line[0].split(":")[1].strip() if answer_line else "A"

        questions.append(Question(q_text, choices, answer))
    return questions

questions = load_questions_from_file("question1.txt")


current_question = 0
score = 0
message = ""
lifeline_used = False

def draw_message(text):
    label = font.render(text, True, (200, 0, 0))
    screen.blit(label, (50, 500))

# Main loop
running = True
while running:
    screen.fill(WHITE)
    if current_question >= len(questions):
        msg = f"🎉 Bạn đã hoàn thành! Điểm: {score}/{len(questions)}"
        final_surf = font.render(msg, True, BLACK)
        screen.blit(final_surf, (100, 300))
    else:
        q = questions[current_question]
        q.draw(screen)
        draw_message(message)

        # Vẽ nút 50:50
        lifeline_button = pygame.Rect(650, 20, 100, 40)
        pygame.draw.rect(screen, GRAY, lifeline_button)
        lifeline_text = font.render("50:50", True, BLACK)
        screen.blit(lifeline_text, (660, 30))

    pygame.display.flip()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()

            # Nếu đã hết câu hỏi thì bấm chuột thoát
            if current_question >= len(questions):
                running = False
                break

            # Kiểm tra 50:50
            if pygame.Rect(650, 20, 100, 40).collidepoint(pos) and not lifeline_used:
                lifeline_used = True
                correct = questions[current_question].answer
                keys = list(questions[current_question].choices.keys())
                keys.remove(correct)
                to_remove = random.sample(keys, 2)
                for k in to_remove:
                    questions[current_question].choices[k] = "❌"
                message = "💡 Đã dùng quyền 50:50!"
                continue

            # Kiểm tra đáp án được click
            selected = questions[current_question].check_click(pos)
            if selected:
                if selected == questions[current_question].answer:
                    score += 1
                    message = "✅ Chính xác!"
                else:
                    message = f"❌ Sai! Đáp án đúng: {questions[current_question].answer}"
                current_question += 1
                pygame.time.delay(1000)

    clock.tick(30)

pygame.quit()
sys.exit()
