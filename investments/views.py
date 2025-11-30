import logging

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from django.db import transaction

from clients.models import ClientMaster, ClientDetailMaster, InvestmentAvenueMaster
from .models import (
    Equity, Demat, Debt, FixedDeposit, MutualFund, 
    PPF, NSC, NPS, Bullion, RealEstate
)

logger = logging.getLogger(__name__)


class InvestmentViewSet(viewsets.ViewSet):
    """ViewSet for handling all investment types"""
    permission_classes = [IsAuthenticated]

    def list(self, request):
        """Get all investments across all types"""
        try:
            investments = []
            
            # Get all investment types
            equity_investments = Equity.objects.select_related('detail_id__client_code', 'detail_id__avenue_id').all()
            demat_investments = Demat.objects.select_related('detail_id__client_code', 'detail_id__avenue_id').all()
            debt_investments = Debt.objects.select_related('detail_id__client_code', 'detail_id__avenue_id').all()
            fd_investments = FixedDeposit.objects.select_related('detail_id__client_code', 'detail_id__avenue_id').all()
            mf_investments = MutualFund.objects.select_related('detail_id__client_code', 'detail_id__avenue_id').all()
            ppf_investments = PPF.objects.select_related('detail_id__client_code', 'detail_id__avenue_id').all()
            nsc_investments = NSC.objects.select_related('detail_id__client_code', 'detail_id__avenue_id').all()
            nps_investments = NPS.objects.select_related('detail_id__client_code', 'detail_id__avenue_id').all()
            bullion_investments = Bullion.objects.select_related('detail_id__client_code', 'detail_id__avenue_id').all()
            real_estate_investments = RealEstate.objects.select_related('detail_id__client_code', 'detail_id__avenue_id').all()
            
            # Serialize each type with error handling for individual items
            for inv in equity_investments:
                try:
                    investments.append(self._serialize_equity(inv))
                except Exception as e:
                    # Log error but continue processing other investments
                    logger.error(f'Error serializing equity investment {getattr(inv, "detail_id", "unknown")}: {str(e)}')
                    continue
            
            for inv in demat_investments:
                try:
                    investments.append(self._serialize_demat(inv))
                except Exception as e:
                    logger.error(f'Error serializing demat investment {getattr(inv, "detail_id", "unknown")}: {str(e)}')
                    continue
                
            for inv in debt_investments:
                try:
                    investments.append(self._serialize_debt(inv))
                except Exception as e:
                    logger.error(f'Error serializing debt investment {getattr(inv, "detail_id", "unknown")}: {str(e)}')
                    continue
                
            for inv in fd_investments:
                try:
                    investments.append(self._serialize_fd(inv))
                except Exception as e:
                    logger.error(f'Error serializing fixed deposit investment {getattr(inv, "detail_id", "unknown")}: {str(e)}')
                    continue
                
            for inv in mf_investments:
                try:
                    investments.append(self._serialize_mf(inv))
                except Exception as e:
                    logger.error(f'Error serializing mutual fund investment {getattr(inv, "detail_id", "unknown")}: {str(e)}')
                    continue
                
            for inv in ppf_investments:
                try:
                    investments.append(self._serialize_ppf(inv))
                except Exception as e:
                    logger.error(f'Error serializing PPF investment {getattr(inv, "detail_id", "unknown")}: {str(e)}')
                    continue
                
            for inv in nsc_investments:
                try:
                    investments.append(self._serialize_nsc(inv))
                except Exception as e:
                    logger.error(f'Error serializing NSC investment {getattr(inv, "detail_id", "unknown")}: {str(e)}')
                    continue
                
            for inv in nps_investments:
                try:
                    investments.append(self._serialize_nps(inv))
                except Exception as e:
                    logger.error(f'Error serializing NPS investment {getattr(inv, "detail_id", "unknown")}: {str(e)}')
                    continue
                
            for inv in bullion_investments:
                try:
                    investments.append(self._serialize_bullion(inv))
                except Exception as e:
                    logger.error(f'Error serializing bullion investment {getattr(inv, "detail_id", "unknown")}: {str(e)}')
                    continue
                
            for inv in real_estate_investments:
                try:
                    investments.append(self._serialize_real_estate(inv))
                except Exception as e:
                    logger.error(f'Error serializing real estate investment {getattr(inv, "detail_id", "unknown")}: {str(e)}')
                    continue
            
            return Response(investments)
        except Exception as e:
            logger.exception('Error in list investments')
            return Response(
                {'error': f'Failed to load investments: {str(e)}'}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    def create(self, request):
        """Create a new investment"""
        data = request.data
        
        try:
            with transaction.atomic():
                # Extract client detail data
                client_detail_data = data.get('client_detail', {})
                investment_type = data.get('investment_type')
                investment_data = data.get('investment_data', {})
                
                # Create ClientDetailMaster first
                client_code_obj = get_object_or_404(ClientMaster, client_code=client_detail_data['client_code'])
                avenue_obj = get_object_or_404(InvestmentAvenueMaster, avenue_id=client_detail_data['avenue_id'])
                
                # Get investment type from the avenue if not provided
                if not investment_type:
                    investment_type = avenue_obj.investment_type
                
                client_detail = ClientDetailMaster.objects.create(
                    client_code=client_code_obj,
                    avenue_id=avenue_obj,
                    account_no=client_detail_data.get('account_no'),
                    folio_no=client_detail_data.get('folio_no'),
                    start_date=client_detail_data['start_date'],
                    end_date=client_detail_data.get('end_date'),
                )
                
                # Create specific investment type
                if investment_type == 'equity':
                    equity = Equity.objects.create(
                        detail_id=client_detail,
                        broker_code=investment_data['broker_code'],
                        stock_symbol=investment_data['stock_symbol'],
                        units=investment_data['units'],
                        buy_price=investment_data['buy_price'],
                        current_price=investment_data['current_price'],
                        buy_date=investment_data['buy_date'],
                        sell_date=investment_data.get('sell_date'),
                    )
                    return Response(self._serialize_equity(equity), status=status.HTTP_201_CREATED)
                
                elif investment_type == 'demat':
                    demat = Demat.objects.create(
                        detail_id=client_detail,
                        dp_id=investment_data['dp_id'],
                        client_id=investment_data['client_id'],
                        broker_code=investment_data['broker_code'],
                        linked_bank=investment_data['linked_bank'],
                    )
                    return Response(self._serialize_demat(demat), status=status.HTTP_201_CREATED)
                
                elif investment_type == 'debt':
                    debt = Debt.objects.create(
                        detail_id=client_detail,
                        company_name=investment_data['company_name'],
                        security_type=investment_data['security_type'],
                        face_value=investment_data['face_value'],
                        coupon_rate=investment_data['coupon_rate'],
                        issue_date=investment_data['issue_date'],
                        maturity_date=investment_data['maturity_date'],
                        interest_freq=investment_data['interest_freq'],
                    )
                    return Response(self._serialize_debt(debt), status=status.HTTP_201_CREATED)
                
                elif investment_type == 'fixed_deposit':
                    fd = FixedDeposit.objects.create(
                        detail_id=client_detail,
                        bank_name=investment_data['bank_name'],
                        principal=investment_data['principal'],
                        interest_rate=investment_data['interest_rate'],
                        start_date=investment_data['start_date'],
                        maturity_date=investment_data['maturity_date'],
                        compounding_type=investment_data['compounding_type'],
                    )
                    return Response(self._serialize_fd(fd), status=status.HTTP_201_CREATED)
                
                elif investment_type == 'mutual_fund':
                    mf = MutualFund.objects.create(
                        detail_id=client_detail,
                        amc=investment_data['amc'],
                        fund_name=investment_data['fund_name'],
                        fund_type=investment_data['fund_type'],
                        folio_no=investment_data['folio_no'],
                        units=investment_data['units'],
                        nav=investment_data['nav'],
                        start_date=investment_data['start_date'],
                        exit_date=investment_data.get('exit_date'),
                    )
                    return Response(self._serialize_mf(mf), status=status.HTTP_201_CREATED)
                
                elif investment_type == 'ppf':
                    ppf = PPF.objects.create(
                        detail_id=client_detail,
                        account_no=investment_data['account_no'],
                        branch=investment_data['branch'],
                        deposits=investment_data['deposits'],
                        interest_rate=investment_data['interest_rate'],
                        start_date=investment_data['start_date'],
                        maturity_date=investment_data['maturity_date'],
                    )
                    return Response(self._serialize_ppf(ppf), status=status.HTTP_201_CREATED)
                
                elif investment_type == 'nsc':
                    nsc = NSC.objects.create(
                        detail_id=client_detail,
                        certificate_no=investment_data['certificate_no'],
                        purchase_amount=investment_data['purchase_amount'],
                        interest_rate=investment_data['interest_rate'],
                        issue_date=investment_data['issue_date'],
                        maturity_date=investment_data['maturity_date'],
                    )
                    return Response(self._serialize_nsc(nsc), status=status.HTTP_201_CREATED)
                
                elif investment_type == 'nps':
                    nps = NPS.objects.create(
                        detail_id=client_detail,
                        pran=investment_data['pran'],
                        fund_type=investment_data['fund_type'],
                        contribution=investment_data['contribution'],
                        pension_provider=investment_data['pension_provider'],
                    )
                    return Response(self._serialize_nps(nps), status=status.HTTP_201_CREATED)
                
                elif investment_type == 'bullion':
                    bullion = Bullion.objects.create(
                        detail_id=client_detail,
                        type=investment_data['type'],
                        form=investment_data['form'],
                        quantity=investment_data['quantity'],
                        purchase_price=investment_data['purchase_price'],
                        current_value=investment_data['current_value'],
                    )
                    return Response(self._serialize_bullion(bullion), status=status.HTTP_201_CREATED)
                
                elif investment_type == 'real_estate':
                    re = RealEstate.objects.create(
                        detail_id=client_detail,
                        property_type=investment_data['property_type'],
                        address=investment_data['address'],
                        registration=investment_data['registration'],
                        purchase_price=investment_data['purchase_price'],
                        current_value=investment_data['current_value'],
                        purchase_date=investment_data['purchase_date'],
                    )
                    return Response(self._serialize_real_estate(re), status=status.HTTP_201_CREATED)
                
                else:
                    return Response(
                        {'error': f'Invalid investment type: {investment_type}'}, 
                        status=status.HTTP_400_BAD_REQUEST
                    )
                    
        except Exception as e:
            return Response(
                {'error': str(e)}, 
                status=status.HTTP_400_BAD_REQUEST
            )

    def retrieve(self, request, pk=None):
        """Get a specific investment by ID"""
        # Try to find the investment across all types
        investment = None
        investment_type = None
        
        try:
            # Get the ClientDetailMaster first
            client_detail = get_object_or_404(ClientDetailMaster, detail_id=pk)
            
            # Try each investment type
            if Equity.objects.filter(detail_id=pk).exists():
                investment = Equity.objects.get(detail_id=pk)
                investment_type = 'equity'
            elif Demat.objects.filter(detail_id=pk).exists():
                investment = Demat.objects.get(detail_id=pk)
                investment_type = 'demat'
            elif Debt.objects.filter(detail_id=pk).exists():
                investment = Debt.objects.get(detail_id=pk)
                investment_type = 'debt'
            elif FixedDeposit.objects.filter(detail_id=pk).exists():
                investment = FixedDeposit.objects.get(detail_id=pk)
                investment_type = 'fixed_deposit'
            elif MutualFund.objects.filter(detail_id=pk).exists():
                investment = MutualFund.objects.get(detail_id=pk)
                investment_type = 'mutual_fund'
            elif PPF.objects.filter(detail_id=pk).exists():
                investment = PPF.objects.get(detail_id=pk)
                investment_type = 'ppf'
            elif NSC.objects.filter(detail_id=pk).exists():
                investment = NSC.objects.get(detail_id=pk)
                investment_type = 'nsc'
            elif NPS.objects.filter(detail_id=pk).exists():
                investment = NPS.objects.get(detail_id=pk)
                investment_type = 'nps'
            elif Bullion.objects.filter(detail_id=pk).exists():
                investment = Bullion.objects.get(detail_id=pk)
                investment_type = 'bullion'
            elif RealEstate.objects.filter(detail_id=pk).exists():
                investment = RealEstate.objects.get(detail_id=pk)
                investment_type = 'real_estate'
            
            if investment is None:
                return Response(
                    {'error': 'Investment not found'}, 
                    status=status.HTTP_404_NOT_FOUND
                )
            
            # Serialize based on type
            if investment_type == 'equity':
                return Response(self._serialize_equity(investment))
            elif investment_type == 'demat':
                return Response(self._serialize_demat(investment))
            elif investment_type == 'debt':
                return Response(self._serialize_debt(investment))
            elif investment_type == 'fixed_deposit':
                return Response(self._serialize_fd(investment))
            elif investment_type == 'mutual_fund':
                return Response(self._serialize_mf(investment))
            elif investment_type == 'ppf':
                return Response(self._serialize_ppf(investment))
            elif investment_type == 'nsc':
                return Response(self._serialize_nsc(investment))
            elif investment_type == 'nps':
                return Response(self._serialize_nps(investment))
            elif investment_type == 'bullion':
                return Response(self._serialize_bullion(investment))
            elif investment_type == 'real_estate':
                return Response(self._serialize_real_estate(investment))
                
        except Exception as e:
            return Response(
                {'error': str(e)}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    def destroy(self, request, pk=None):
        """Delete an investment"""
        try:
            # Find and delete the investment
            if Equity.objects.filter(detail_id=pk).exists():
                Equity.objects.filter(detail_id=pk).delete()
            elif Demat.objects.filter(detail_id=pk).exists():
                Demat.objects.filter(detail_id=pk).delete()
            elif Debt.objects.filter(detail_id=pk).exists():
                Debt.objects.filter(detail_id=pk).delete()
            elif FixedDeposit.objects.filter(detail_id=pk).exists():
                FixedDeposit.objects.filter(detail_id=pk).delete()
            elif MutualFund.objects.filter(detail_id=pk).exists():
                MutualFund.objects.filter(detail_id=pk).delete()
            elif PPF.objects.filter(detail_id=pk).exists():
                PPF.objects.filter(detail_id=pk).delete()
            elif NSC.objects.filter(detail_id=pk).exists():
                NSC.objects.filter(detail_id=pk).delete()
            elif NPS.objects.filter(detail_id=pk).exists():
                NPS.objects.filter(detail_id=pk).delete()
            elif Bullion.objects.filter(detail_id=pk).exists():
                Bullion.objects.filter(detail_id=pk).delete()
            elif RealEstate.objects.filter(detail_id=pk).exists():
                RealEstate.objects.filter(detail_id=pk).delete()
            else:
                return Response(
                    {'error': 'Investment not found'}, 
                    status=status.HTTP_404_NOT_FOUND
                )
            
            # Also delete the ClientDetailMaster
            ClientDetailMaster.objects.filter(detail_id=pk).delete()
            
            return Response(status=status.HTTP_204_NO_CONTENT)
            
        except Exception as e:
            return Response(
                {'error': str(e)}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    def update(self, request, pk=None):
        """Update an investment"""
        try:
            data = request.data
            investment_data = data.get('investment_data', {})
            
            # Find and update the investment
            if Equity.objects.filter(detail_id=pk).exists():
                equity = Equity.objects.get(detail_id=pk)
                for key, value in investment_data.items():
                    setattr(equity, key, value)
                equity.save()
                return Response(self._serialize_equity(equity))
            
            elif Demat.objects.filter(detail_id=pk).exists():
                demat = Demat.objects.get(detail_id=pk)
                for key, value in investment_data.items():
                    setattr(demat, key, value)
                demat.save()
                return Response(self._serialize_demat(demat))
            
            elif Debt.objects.filter(detail_id=pk).exists():
                debt = Debt.objects.get(detail_id=pk)
                for key, value in investment_data.items():
                    setattr(debt, key, value)
                debt.save()
                return Response(self._serialize_debt(debt))
            
            elif FixedDeposit.objects.filter(detail_id=pk).exists():
                fd = FixedDeposit.objects.get(detail_id=pk)
                for key, value in investment_data.items():
                    setattr(fd, key, value)
                fd.save()
                return Response(self._serialize_fd(fd))
            
            elif MutualFund.objects.filter(detail_id=pk).exists():
                mf = MutualFund.objects.get(detail_id=pk)
                for key, value in investment_data.items():
                    setattr(mf, key, value)
                mf.save()
                return Response(self._serialize_mf(mf))
            
            elif PPF.objects.filter(detail_id=pk).exists():
                ppf = PPF.objects.get(detail_id=pk)
                for key, value in investment_data.items():
                    setattr(ppf, key, value)
                ppf.save()
                return Response(self._serialize_ppf(ppf))
            
            elif NSC.objects.filter(detail_id=pk).exists():
                nsc = NSC.objects.get(detail_id=pk)
                for key, value in investment_data.items():
                    setattr(nsc, key, value)
                nsc.save()
                return Response(self._serialize_nsc(nsc))
            
            elif NPS.objects.filter(detail_id=pk).exists():
                nps = NPS.objects.get(detail_id=pk)
                for key, value in investment_data.items():
                    setattr(nps, key, value)
                nps.save()
                return Response(self._serialize_nps(nps))
            
            elif Bullion.objects.filter(detail_id=pk).exists():
                bullion = Bullion.objects.get(detail_id=pk)
                for key, value in investment_data.items():
                    setattr(bullion, key, value)
                bullion.save()
                return Response(self._serialize_bullion(bullion))
            
            elif RealEstate.objects.filter(detail_id=pk).exists():
                re = RealEstate.objects.get(detail_id=pk)
                for key, value in investment_data.items():
                    setattr(re, key, value)
                re.save()
                return Response(self._serialize_real_estate(re))
            
            else:
                return Response(
                    {'error': 'Investment not found'}, 
                    status=status.HTTP_404_NOT_FOUND
                )
                
        except Exception as e:
            return Response(
                {'error': str(e)}, 
                status=status.HTTP_400_BAD_REQUEST
            )

    # Helper methods to safely convert values
    def _safe_float(self, value):
        """Safely convert Decimal or None to float"""
        if value is None:
            return None
        try:
            return float(value)
        except (TypeError, ValueError):
            return None
    
    def _safe_date_iso(self, value):
        """Safely convert date to ISO format string"""
        if value is None:
            return None
        try:
            if hasattr(value, 'isoformat'):
                return value.isoformat()
            return str(value)
        except Exception:
            return None

    # Helper methods to serialize each investment type
    def _serialize_equity(self, equity):
        if equity.detail_id is None:
            raise ValueError("Equity investment missing detail_id")
        return {
            'detail_id': equity.detail_id.detail_id if equity.detail_id else None,
            'broker_code': equity.broker_code if equity.broker_code else None,
            'stock_symbol': equity.stock_symbol if equity.stock_symbol else None,
            'units': self._safe_float(equity.units),
            'buy_price': self._safe_float(equity.buy_price),
            'current_price': self._safe_float(equity.current_price),
            'buy_date': self._safe_date_iso(equity.buy_date),
            'sell_date': self._safe_date_iso(equity.sell_date),
            'created_at': self._safe_date_iso(equity.created_at),
            'updated_at': self._safe_date_iso(equity.updated_at),
        }

    def _serialize_demat(self, demat):
        if demat.detail_id is None:
            raise ValueError("Demat investment missing detail_id")
        return {
            'detail_id': demat.detail_id.detail_id if demat.detail_id else None,
            'dp_id': demat.dp_id if demat.dp_id else None,
            'client_id': demat.client_id if demat.client_id else None,
            'broker_code': demat.broker_code if demat.broker_code else None,
            'linked_bank': demat.linked_bank if demat.linked_bank else None,
            'created_at': self._safe_date_iso(demat.created_at),
            'updated_at': self._safe_date_iso(demat.updated_at),
        }

    def _serialize_debt(self, debt):
        if debt.detail_id is None:
            raise ValueError("Debt investment missing detail_id")
        return {
            'detail_id': debt.detail_id.detail_id if debt.detail_id else None,
            'company_name': debt.company_name if debt.company_name else None,
            'security_type': debt.security_type if debt.security_type else None,
            'face_value': self._safe_float(debt.face_value),
            'coupon_rate': self._safe_float(debt.coupon_rate),
            'issue_date': self._safe_date_iso(debt.issue_date),
            'maturity_date': self._safe_date_iso(debt.maturity_date),
            'interest_freq': debt.interest_freq if debt.interest_freq else None,
            'created_at': self._safe_date_iso(debt.created_at),
            'updated_at': self._safe_date_iso(debt.updated_at),
        }

    def _serialize_fd(self, fd):
        if fd.detail_id is None:
            raise ValueError("Fixed Deposit investment missing detail_id")
        return {
            'detail_id': fd.detail_id.detail_id if fd.detail_id else None,
            'bank_name': fd.bank_name if fd.bank_name else None,
            'principal': self._safe_float(fd.principal),
            'interest_rate': self._safe_float(fd.interest_rate),
            'start_date': self._safe_date_iso(fd.start_date),
            'maturity_date': self._safe_date_iso(fd.maturity_date),
            'compounding_type': fd.compounding_type if fd.compounding_type else None,
            'created_at': self._safe_date_iso(fd.created_at),
            'updated_at': self._safe_date_iso(fd.updated_at),
        }

    def _serialize_mf(self, mf):
        if mf.detail_id is None:
            raise ValueError("Mutual Fund investment missing detail_id")
        return {
            'detail_id': mf.detail_id.detail_id if mf.detail_id else None,
            'amc': mf.amc if mf.amc else None,
            'fund_name': mf.fund_name if mf.fund_name else None,
            'fund_type': mf.fund_type if mf.fund_type else None,
            'folio_no': mf.folio_no if mf.folio_no else None,
            'units': self._safe_float(mf.units),
            'nav': self._safe_float(mf.nav),
            'start_date': self._safe_date_iso(mf.start_date),
            'exit_date': self._safe_date_iso(mf.exit_date),
            'created_at': self._safe_date_iso(mf.created_at),
            'updated_at': self._safe_date_iso(mf.updated_at),
        }

    def _serialize_ppf(self, ppf):
        if ppf.detail_id is None:
            raise ValueError("PPF investment missing detail_id")
        return {
            'detail_id': ppf.detail_id.detail_id if ppf.detail_id else None,
            'account_no': ppf.account_no if ppf.account_no else None,
            'branch': ppf.branch if ppf.branch else None,
            'deposits': self._safe_float(ppf.deposits),
            'interest_rate': self._safe_float(ppf.interest_rate),
            'start_date': self._safe_date_iso(ppf.start_date),
            'maturity_date': self._safe_date_iso(ppf.maturity_date),
            'created_at': self._safe_date_iso(ppf.created_at),
            'updated_at': self._safe_date_iso(ppf.updated_at),
        }

    def _serialize_nsc(self, nsc):
        if nsc.detail_id is None:
            raise ValueError("NSC investment missing detail_id")
        return {
            'detail_id': nsc.detail_id.detail_id if nsc.detail_id else None,
            'certificate_no': nsc.certificate_no if nsc.certificate_no else None,
            'purchase_amount': self._safe_float(nsc.purchase_amount),
            'interest_rate': self._safe_float(nsc.interest_rate),
            'issue_date': self._safe_date_iso(nsc.issue_date),
            'maturity_date': self._safe_date_iso(nsc.maturity_date),
            'created_at': self._safe_date_iso(nsc.created_at),
            'updated_at': self._safe_date_iso(nsc.updated_at),
        }

    def _serialize_nps(self, nps):
        if nps.detail_id is None:
            raise ValueError("NPS investment missing detail_id")
        return {
            'detail_id': nps.detail_id.detail_id if nps.detail_id else None,
            'pran': nps.pran if nps.pran else None,
            'fund_type': nps.fund_type if nps.fund_type else None,
            'contribution': self._safe_float(nps.contribution),
            'pension_provider': nps.pension_provider if nps.pension_provider else None,
            'created_at': self._safe_date_iso(nps.created_at),
            'updated_at': self._safe_date_iso(nps.updated_at),
        }

    def _serialize_bullion(self, bullion):
        if bullion.detail_id is None:
            raise ValueError("Bullion investment missing detail_id")
        return {
            'detail_id': bullion.detail_id.detail_id if bullion.detail_id else None,
            'type': bullion.type if bullion.type else None,
            'form': bullion.form if bullion.form else None,
            'quantity': self._safe_float(bullion.quantity),
            'purchase_price': self._safe_float(bullion.purchase_price),
            'current_value': self._safe_float(bullion.current_value),
            'created_at': self._safe_date_iso(bullion.created_at),
            'updated_at': self._safe_date_iso(bullion.updated_at),
        }

    def _serialize_real_estate(self, re):
        if re.detail_id is None:
            raise ValueError("Real Estate investment missing detail_id")
        return {
            'detail_id': re.detail_id.detail_id if re.detail_id else None,
            'property_type': re.property_type if re.property_type else None,
            'address': re.address if re.address else None,
            'registration': re.registration if re.registration else None,
            'purchase_price': self._safe_float(re.purchase_price),
            'current_value': self._safe_float(re.current_value),
            'purchase_date': self._safe_date_iso(re.purchase_date),
            'created_at': self._safe_date_iso(re.created_at),
            'updated_at': self._safe_date_iso(re.updated_at),
        }
