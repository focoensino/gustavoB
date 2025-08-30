const int PINO_X = A0;
const int PINO_Y = A1;
const int PINO_BOTAO = 2;

unsigned long ultimoEnvio = 0;
const unsigned intervaloMs = 20;

void setup() {
pinMode(PINO_BOTAO,INPUT);
Serial.begin(115200);

}

void loop() {
unsigned long agora = millis();
if (agora - ultimoEnvio >=intervaloMs){
  ultimoEnvio = agora;
  
  int eixoX = analogRead(PINO_X);
  int eixoY = analogRead(PINO_Y);
  int BOTAO = digitalRead(PINO_BOTAO);

  Serial.print(eixoX);
  Serial.print(',');
  Serial.print(eixoY);
  Serial.print(',');
  Serial.println(BOTAO);
  }
}
