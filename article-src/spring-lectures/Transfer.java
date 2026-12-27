@Entity
public class Account {
    // id, name, balance (BigDecimal)
    public void debit(BigDecimal amount) {
        if (amount == null || amount.signum() <= 0) throw new IllegalArgumentException("amount must be positive");
        if (balance.compareTo(amount) < 0) throw new InsufficientBalanceException("not enough money");
        balance = balance.subtract(amount);
    }
    public void credit(BigDecimal amount) { balance = balance.add(amount); }
}

@Service
public class TransferService {
    // accountRepository, transferRepository, constructor

    @Transactional
    public void transfer(Long fromId, Long toId, BigDecimal amount) {
        Account from = accountRepository.findById(fromId).orElseThrow(() -> new ResourceNotFoundException("from"));
        Account to = accountRepository.findById(toId).orElseThrow(() -> new ResourceNotFoundException("to"));

        from.debit(amount);                                                     // 1
        to.credit(amount);                                                      // 2
        transferRepository.save(new TransferRecord(fromId, toId, amount));      // 3
    }
}
