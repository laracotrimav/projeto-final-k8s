variable "aws_region" {
  description = "Região da AWS"
  type        = string
  default     = "us-east-1"
}

variable "instance_type" {
  description = "Tipo das instâncias EC2"
  type        = string
  default     = "t3.medium"
}

variable "key_name" {
  description = "Nome do par de chaves SSH da AWS"
  type        = string
  default     = "projeto-k8s-key"
}

variable "worker_count" {
  description = "Quantidade de nós workers"
  type        = number
  default     = 2
}